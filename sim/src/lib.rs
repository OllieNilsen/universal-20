//! Iterated learning of noun phrase order (Dem, Num, A, N).
//!
//! A child hears random phrases from a parent's language, picks the grammar that
//! best explains them, and passes it on. The result of a run is the long-run share
//! of each of the 16 orders the grammar allows. See the README for the assumptions.

pub const N_ORDERS: usize = 16;
/// The 16 orders, as 0 = Dem, 1 = Num, 2 = A, 3 = N, with Dryer's (2018) adjusted frequency.
/// Same row order as data/dryer2018.csv, which the web page relies on; a test checks this.
pub const ORDERS: [([u8; 4], f64); N_ORDERS] = [
    ([3, 2, 1, 0], 44.17), ([0, 1, 2, 3], 35.56), ([0, 3, 2, 1], 29.95), ([0, 1, 3, 2], 22.12),
    ([3, 2, 0, 1], 14.80), ([1, 3, 2, 0], 14.54), ([0, 3, 1, 2], 9.75), ([3, 0, 2, 1], 9.00),
    ([3, 1, 2, 0], 9.00), ([3, 0, 1, 2], 5.67), ([0, 2, 3, 1], 5.34), ([1, 2, 3, 0], 4.00),
    ([2, 3, 1, 0], 3.00), ([1, 3, 0, 2], 3.00), ([2, 3, 0, 1], 2.50), ([3, 1, 0, 2], 1.00),
];
/// Relative clauses precede the noun in 141 of 720 languages (Dryer 2013).
const REL_BEFORE: f64 = 141.0 / 720.0;
const SUBSETS: [&[u8]; 7] = [&[0], &[1], &[2], &[0, 1], &[0, 2], &[1, 2], &[0, 1, 2]];
const LEARNERS: usize = 200;

pub struct Rng(u64);
impl Rng {
    pub fn new(seed: u64) -> Self {
        Rng(seed.wrapping_mul(0x9E37_79B9_7F4A_7C15) ^ 0xD1B5_4A32_D192_ED03)
    }
    fn next(&mut self) -> u64 {
        // SplitMix64
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
    /// Uniform in (0, 1).
    pub fn unit(&mut self) -> f64 {
        ((self.next() >> 12) as f64 + 0.5) / (1u64 << 52) as f64
    }
    fn between(&mut self, a: f64, b: f64) -> f64 {
        a + (b - a) * self.unit()
    }
    fn log_between(&mut self, a: f64, b: f64) -> f64 {
        self.between(a.ln(), b.ln()).exp()
    }
}

/// Settings of a run. `None` means: draw at random from the range in the README.
#[derive(Clone, Copy, Default)]
pub struct Settings {
    pub habit: bool,
    pub waiting: bool,
    /// Modifier that the child expects on the same side as relative clauses.
    pub relative: Option<usize>,
    /// Pick a grammar in proportion to belief, instead of the best one.
    pub sampler: bool,
    pub phrases: Option<f64>,
    pub undo_rate: Option<f64>,
    pub error_rate: Option<f64>,
}

fn before_noun(order: &[u8; 4], m: u8) -> bool {
    let pos = |x| order.iter().position(|&y| y == x).unwrap();
    pos(m) < pos(3)
}

/// The same order with every detour undone: modifiers after N closest-first.
pub fn undone(order: &[u8; 4]) -> [u8; 4] {
    let n = order.iter().position(|&y| y == 3).unwrap();
    let mut o = *order;
    o[n + 1..].sort_unstable_by(|a, b| b.cmp(a));
    o
}

/// Every (subset, order) a child can hear.
fn phrases() -> Vec<(usize, Vec<u8>)> {
    fn permute(rest: &[u8], done: &mut Vec<u8>, s: usize, out: &mut Vec<(usize, Vec<u8>)>) {
        if rest.is_empty() {
            out.push((s, done.clone()));
        }
        for (i, &x) in rest.iter().enumerate() {
            let mut r = rest.to_vec();
            r.remove(i);
            done.push(x);
            permute(&r, done, s, out);
            done.pop();
        }
    }
    let mut out = Vec::new();
    for (s, set) in SUBSETS.iter().enumerate() {
        let mut words = set.to_vec();
        words.push(3);
        permute(&words, &mut Vec::new(), s, &mut out);
    }
    out
}

/// Stationary distribution of a 16-state chain, by Gaussian elimination.
fn stationary(t: &[[f64; N_ORDERS]; N_ORDERS]) -> [f64; N_ORDERS] {
    const N: usize = N_ORDERS;
    let mut a = [[0.0; N + 1]; N];
    for r in 0..N {
        for c in 0..N {
            a[r][c] = if r == N - 1 { 1.0 } else { t[c][r] - if r == c { 1.0 } else { 0.0 } };
        }
    }
    a[N - 1][N] = 1.0;
    for i in 0..N {
        let p = (i..N).max_by(|&x, &y| a[x][i].abs().total_cmp(&a[y][i].abs())).unwrap();
        a.swap(i, p);
        let pivot = a[i];
        for (r, row) in a.iter_mut().enumerate() {
            if r != i {
                let f = row[i] / pivot[i];
                for c in i..=N {
                    row[c] -= f * pivot[c];
                }
            }
        }
    }
    std::array::from_fn(|i| (a[i][N] / a[i][i]).max(0.0))
}

/// One run: the long-run share of each order.
pub fn simulate(seed: u64, s: &Settings) -> [f64; N_ORDERS] {
    let g = &mut Rng::new(seed);
    // All settings are drawn every time, so that fixing one leaves the others unchanged.
    let n = g.log_between(5.0, 300.0);
    let n = s.phrases.unwrap_or(n).max(1.0) as usize;
    let two = g.between(0.05, 0.3);
    let three = g.between(0.005, 0.05);
    let e: [f64; 3] = std::array::from_fn(|_| -g.unit().ln());
    let used = e.map(|x| x / e.iter().sum::<f64>());
    let error = g.between(0.01, 0.1);
    let error = s.error_rate.unwrap_or(error).clamp(0.0001, 1.0);
    let undo = g.between(0.01, 0.2);
    let undo = if s.waiting { s.undo_rate.unwrap_or(undo) } else { 0.0 };
    let habit = g.log_between(0.1, 1.0);
    let link = g.log_between(1.0, 10.0);

    let pairs = used[0] * used[1] + used[0] * used[2] + used[1] * used[2];
    let p_subset: [f64; 7] = std::array::from_fn(|i| match SUBSETS[i] {
        [a] => (1.0 - two - three) * used[*a as usize],
        [a, b] => two * used[*a as usize] * used[*b as usize] / pairs,
        _ => three,
    });

    let heard = phrases();
    let says = |order: &[u8; 4], p: &[u8]| {
        order.iter().filter(|x| p.contains(x)).eq(p.iter()) as u8 as f64
    };
    let mut speak = [const { Vec::new() }; N_ORDERS]; // cumulative probability of each phrase
    let mut log_like = [const { Vec::new() }; N_ORDERS];
    for (i, (order, _)) in ORDERS.iter().enumerate() {
        let nested = undone(order);
        let mut total = 0.0;
        for (sub, p) in &heard {
            let noise = error / (1..=p.len()).product::<usize>() as f64;
            let say = (1.0 - undo) * says(order, p) + undo * says(&nested, p);
            total += ((1.0 - error) * say + noise) * p_subset[*sub];
            speak[i].push(total);
            // The child allows for errors, but does not know that speakers undo detours.
            log_like[i].push(((1.0 - error) * says(order, p) + noise).ln());
        }
        speak[i].iter_mut().for_each(|x| *x /= total);
    }

    let prior: [f64; N_ORDERS] = std::array::from_fn(|i| {
        if !s.habit {
            return 0.0;
        }
        // Beta-binomial on the number of modifiers before N.
        let k = (0..3).filter(|&m| before_noun(&ORDERS[i].0, m)).count();
        let rise = |k: usize| (0..k).map(|j| (habit + j as f64).ln()).sum::<f64>();
        rise(k) + rise(3 - k)
    });

    let mut share = [0.0; N_ORDERS];
    for (rel_before, weight) in [(false, 1.0 - REL_BEFORE), (true, REL_BEFORE)] {
        let q: [f64; N_ORDERS] = std::array::from_fn(|i| {
            let same = s.relative.is_some_and(|m| before_noun(&ORDERS[i].0, m as u8) == rel_before);
            prior[i] + if same { link.ln() } else { 0.0 }
        });
        let mut t = [[0.002 / N_ORDERS as f64; N_ORDERS]; N_ORDERS];
        for parent in 0..N_ORDERS {
            for _ in 0..LEARNERS {
                let mut belief = q;
                for _ in 0..n {
                    let u = g.unit();
                    let h = speak[parent].partition_point(|&c| c < u).min(heard.len() - 1);
                    for (b, l) in belief.iter_mut().zip(&log_like) {
                        *b += l[h];
                    }
                }
                let noise = if s.sampler { 1.0 } else { 1e-6 };
                let pick = belief.map(|b| b - noise * (-g.unit().ln()).ln());
                let best = (0..N_ORDERS).max_by(|&a, &b| pick[a].total_cmp(&pick[b])).unwrap();
                t[parent][best] += 0.998 / LEARNERS as f64;
            }
        }
        let v = stationary(&t);
        let sum: f64 = v.iter().sum();
        for i in 0..N_ORDERS {
            share[i] += weight * v[i] / sum;
        }
    }
    share
}

fn ranks(x: &[f64; N_ORDERS]) -> [f64; N_ORDERS] {
    std::array::from_fn(|i| {
        let below = x.iter().filter(|&&y| y < x[i] - 1e-12).count() as f64;
        let tied = x.iter().filter(|&&y| (y - x[i]).abs() <= 1e-12).count() as f64;
        below + (tied + 1.0) / 2.0
    })
}

/// Spearman rank correlation. NaN if either side is constant.
pub fn rank_correlation(a: &[f64; N_ORDERS], b: &[f64; N_ORDERS]) -> f64 {
    let (a, b) = (ranks(a), ranks(b));
    let mean = (N_ORDERS as f64 + 1.0) / 2.0;
    let dot = |x: &[f64], y: &[f64]| x.iter().zip(y).map(|(p, q)| (p - mean) * (q - mean)).sum::<f64>();
    dot(&a, &b) / (dot(&a, &a) * dot(&b, &b)).sqrt()
}

pub fn frequencies() -> [f64; N_ORDERS] {
    ORDERS.map(|o| o.1)
}

/// Share of random shuffles of the real frequencies that fit at least as well.
pub fn shuffle_p(share: &[f64; N_ORDERS], shuffles: usize) -> f64 {
    let mut f = frequencies();
    let real = rank_correlation(share, &f);
    let g = &mut Rng::new(1);
    let mut hits = 0;
    for _ in 0..shuffles {
        for i in (1..N_ORDERS).rev() {
            f.swap(i, (g.unit() * (i + 1) as f64) as usize);
        }
        hits += (rank_correlation(share, &f) >= real - 1e-12) as usize;
    }
    (hits + 1) as f64 / (shuffles + 1) as f64
}

/// Plain exports for WebAssembly. A negative number means "random" or "none".
pub mod wasm {
    use super::*;
    use std::ptr::addr_of_mut;
    static mut SHARE: [f64; N_ORDERS] = [0.0; N_ORDERS];

    /// Buffer of 16 numbers, shared with JavaScript. WebAssembly here is single-threaded.
    #[no_mangle]
    pub extern "C" fn buffer() -> *mut f64 {
        addr_of_mut!(SHARE) as *mut f64
    }
    #[no_mangle]
    #[allow(clippy::too_many_arguments)]
    pub extern "C" fn run(seed: u32, habit: u32, waiting: u32, relative: i32, sampler: u32, phrases: f64, undo: f64, error: f64) {
        let opt = |x: f64| (x >= 0.0).then_some(x);
        let s = Settings {
            habit: habit != 0,
            waiting: waiting != 0,
            relative: usize::try_from(relative).ok().filter(|&m| m < 3),
            sampler: sampler != 0,
            phrases: opt(phrases),
            undo_rate: opt(undo),
            error_rate: opt(error),
        };
        unsafe { *addr_of_mut!(SHARE) = simulate(seed as u64, &s) }
    }
    #[no_mangle]
    pub extern "C" fn fit() -> f64 {
        rank_correlation(unsafe { &*addr_of_mut!(SHARE) }, &frequencies())
    }
    #[no_mangle]
    pub extern "C" fn fit_p(shuffles: u32) -> f64 {
        shuffle_p(unsafe { &*addr_of_mut!(SHARE) }, shuffles as usize)
    }
}
