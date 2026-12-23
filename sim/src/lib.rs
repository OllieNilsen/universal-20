//! Iterated learning of noun phrase order (Dem, Num, A, N).
//!
//! A child hears random phrases from a parent's language, picks the grammar that
//! best explains them, and passes it on. The result of a run is the long-run share
//! of each of the 16 orders the grammar allows. See the README for the assumptions.

pub const N_ORDERS: usize = 24;
/// All orders, as 0 = Dem, 1 = Num, 2 = A, 3 = N, with Dryer's (2018) adjusted frequency.
/// Same row order as data/dryer2018.csv, which the web page relies on; a test checks this.
pub const ORDERS: [(Order, f64); N_ORDERS] = [
    ([3, 2, 1, 0], 44.17), ([0, 1, 2, 3], 35.56), ([0, 3, 2, 1], 29.95), ([0, 1, 3, 2], 22.12),
    ([3, 2, 0, 1], 14.80), ([1, 3, 2, 0], 14.54), ([0, 3, 1, 2], 9.75), ([3, 0, 2, 1], 9.00),
    ([3, 1, 2, 0], 9.00), ([3, 0, 1, 2], 5.67), ([0, 2, 3, 1], 5.34), ([1, 2, 3, 0], 4.00),
    ([2, 3, 1, 0], 3.00), ([1, 3, 0, 2], 3.00), ([2, 3, 0, 1], 2.50), ([0, 2, 1, 3], 2.00),
    ([1, 0, 2, 3], 2.00), ([3, 1, 0, 2], 1.00), ([1, 2, 0, 3], 0.00), ([1, 0, 3, 2], 0.00),
    ([2, 0, 3, 1], 0.00), ([2, 0, 1, 3], 0.00), ([2, 1, 0, 3], 0.00), ([2, 1, 3, 0], 0.00),
];
pub type Order = [u8; 4];
pub type Shares = [f64; N_ORDERS];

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

/// Which orders are possible, and what each account adds of its own. See COMPARISON.md.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Default)]
pub enum Account {
    /// L: a detour is sometimes undone.
    #[default]
    Lifting,
    /// L17: as L, but N is lifted, not the modifier. This adds Dem A Num N. See python/lifting.py.
    LiftedNoun,
    /// O: one rule, lifting that also applies to a phrase with an open argument (ONE_RULE.md). Such a lift is sometimes undone.
    OneRule,
    /// M1: waiting after N is sometimes undone.
    StackAfterNoun,
    /// M2: all waiting is sometimes undone.
    StackAnywhere,
    /// M3: the two harmonic orders are easier to learn (Medeiros).
    StackHarmonic,
    /// A: movement from a free base is sometimes undone (Abels and Neeleman's 14 orders).
    FreeBase,
    /// C1: movement from one base is sometimes undone (Cinque's 14 orders).
    OneBase,
    /// C2: marked movements are dispreferred (Cinque).
    Markedness,
    /// N1: all 24 orders and nothing else.
    Anything,
    /// N2: all 24 orders, sometimes put back in closest-first order.
    AnythingNested,
}
pub const ACCOUNTS: [Account; 9] = [
    Account::Lifting, Account::StackAfterNoun, Account::StackAnywhere, Account::StackHarmonic, Account::FreeBase,
    Account::OneBase, Account::Markedness, Account::Anything, Account::AnythingNested,
];
/// Cinque's marked steps for the 14 orders, in the row order of ORDERS (Dryer 2018, Table 11).
const MARKED: [f64; N_ORDERS] = [
    0.0, 0.0, 1.0, 1.0, 1.0, 2.5, 2.0, 1.5, 1.0, 1.0, 2.5, 2.0, 2.5, 0.0, 3.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0,
];

impl Account {
    pub fn allows(self, order: &Order) -> bool {
        let n = noun(order);
        match self {
            // Words before N are lifted, so the closest combines first; anything goes after N.
            Account::Lifting => order[..n].is_sorted(),
            Account::LiftedNoun => order[..n].is_sorted() || *order == [0, 2, 1, 3],
            Account::Anything | Account::AnythingNested => true,
            // Cinque's 14: no middle ... highest ... lowest.
            _ => !(0..4).any(|i| (i + 1..4).any(|j| (j + 1..4).any(|k| order[j] < order[i] && order[i] < order[k]))),
        }
    }
    /// What a speaker says when the account's extra operation is left out.
    /// More than one answer if the order has several sources; they are equally likely.
    pub fn undone(self, order: &Order) -> Vec<Order> {
        let n = noun(order);
        let mut o = *order;
        match self {
            Account::LiftedNoun if o == [0, 2, 1, 3] => o = [0, 1, 3, 2],
            Account::Lifting | Account::LiftedNoun | Account::StackAfterNoun | Account::OneRule => o[n + 1..].sort_unstable_by(|a, b| b.cmp(a)),
            Account::AnythingNested => {
                o[..n].sort_unstable();
                o[n + 1..].sort_unstable_by(|a, b| b.cmp(a));
            }
            Account::StackAnywhere => o = [3, 2, 1, 0],
            Account::OneBase => o = [0, 1, 2, 3],
            Account::FreeBase => return sources(order),
            _ => {}
        }
        vec![o]
    }
    /// Lifts: one for each modifier before the noun, except a detoured one.
    fn lifts(self, order: &Order) -> usize {
        noun(order) - (self == Account::LiftedNoun && *order == [0, 2, 1, 3]) as usize
    }
    /// Words that are lifted. The word that completes the phrase below a modifier in front is lifted to take it.
    /// If the next modifier up is in front too, the same word takes both.
    fn lifted_words(self, order: &Order) -> usize {
        let front = |m: u8| before_noun(order, m) && !(self == Account::LiftedNoun && *order == [0, 2, 1, 3] && m == 2);
        (0..3).filter(|&m| front(m) && !(m < 2 && front(m + 1))).count()
    }
    /// Times that lifting starts and then stops before the top of the noun phrase.
    fn stops(self, order: &Order) -> usize {
        // N Num A Dem: the adjective is lifted to take the numeral, before N, and then stops.
        let open = self == Account::OneRule && *order == [3, 1, 2, 0];
        (1..3).filter(|&m| before_noun(order, m) && !before_noun(order, m - 1)).count() + open as usize
    }
    /// Steps by which the child prefers this order, before hearing anything.
    fn preference(self, row: usize) -> f64 {
        match self {
            Account::StackHarmonic => is_harmonic(&ORDERS[row].0) as u8 as f64,
            Account::Markedness => -MARKED[row],
            _ => 0.0,
        }
    }
}

/// Orders with no movement: each modifier in turn, closest first, goes before or after the phrase so far.
fn bases() -> Vec<Order> {
    (0..8u8)
        .map(|sides| {
            let mut o = vec![3u8];
            for m in [2u8, 1, 0] {
                if sides >> m & 1 == 1 { o.insert(0, m) } else { o.push(m) }
            }
            o.try_into().unwrap()
        })
        .collect()
}

/// The free-base orders from which one leftward movement of a constituent containing N gives this order.
fn sources(order: &Order) -> Vec<Order> {
    if bases().contains(order) {
        return vec![*order];
    }
    let mut found = Vec::new();
    for b in bases() {
        // Constituents that contain N: stretches of the base holding A..N, or Num..N, or N alone.
        for low in [3u8, 2, 1] {
            let start = b.iter().position(|&x| x >= low).unwrap();
            let len = 4 - low as usize;
            for to in 0..start {
                let mut o = b.to_vec();
                let part: Vec<u8> = o.drain(start..start + len).collect();
                o.splice(to..to, part);
                if o == order {
                    found.push(b);
                }
            }
        }
    }
    found.sort_unstable();
    found.dedup();
    assert!(!found.is_empty(), "{order:?} has no source");
    found
}

/// How lifting is counted, if it has a cost.
#[derive(Clone, Copy, Default, PartialEq, Eq)]
pub enum Follow {
    #[default]
    Free,
    /// Every lift: every modifier before the noun.
    EachLift,
    /// Every lifted word. A word that is lifted again and again, to take several modifiers in a row, counts once.
    EachWord,
    /// Every stop: a modifier in front whose next modifier up follows. Lifting on to the top costs nothing.
    EachStop,
}

/// Settings of a run. `None` means: draw at random from the range in the README.
#[derive(Clone, Copy, Default)]
pub struct Settings {
    pub account: Account,
    pub habit: bool,
    /// The child prefers the two harmonic orders (Abels and Neeleman 2023).
    pub harmony: bool,
    /// The child prefers the noun before the adjective (Abels and Neeleman 2023).
    pub noun_first: bool,
    /// The child prefers modifiers to follow: a cost for lifting.
    pub follow: Follow,
    /// Use the account's own ingredient ("waiting" for lifting and detours).
    pub own: bool,
    /// Modifier that the child expects on the same side as relative clauses.
    pub relative: Option<usize>,
    /// Pick a grammar in proportion to belief, instead of the best one.
    pub sampler: bool,
    pub phrases: Option<f64>,
    pub undo_rate: Option<f64>,
    pub error_rate: Option<f64>,
}

fn noun(order: &Order) -> usize {
    order.iter().position(|&y| y == 3).unwrap()
}

/// All modifiers on one side, in closest-first order.
fn is_harmonic(order: &Order) -> bool {
    matches!(order, [3, 2, 1, 0] | [0, 1, 2, 3])
}

fn before_noun(order: &Order, m: u8) -> bool {
    order[..noun(order)].contains(&m)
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

/// Stationary distribution of a chain, by Gaussian elimination.
fn stationary(t: &[Vec<f64>]) -> Vec<f64> {
    let n = t.len();
    let mut a: Vec<Vec<f64>> = (0..n)
        .map(|r| {
            let mut row: Vec<f64> =
                (0..n).map(|c| if r == n - 1 { 1.0 } else { t[c][r] - (r == c) as u8 as f64 }).collect();
            row.push((r == n - 1) as u8 as f64);
            row
        })
        .collect();
    for i in 0..n {
        let p = (i..n).max_by(|&x, &y| a[x][i].abs().total_cmp(&a[y][i].abs())).unwrap();
        a.swap(i, p);
        let pivot = a[i].clone();
        for (r, row) in a.iter_mut().enumerate() {
            if r != i {
                let f = row[i] / pivot[i];
                for c in i..=n {
                    row[c] -= f * pivot[c];
                }
            }
        }
    }
    (0..n).map(|i| (a[i][n] / a[i][i]).max(0.0)).collect()
}

/// One speech community: how adults speak each grammar, and what children expect.
struct Community {
    /// Rows of ORDERS that the account allows.
    rows: Vec<usize>,
    /// Phrases each child hears.
    n: usize,
    /// For each grammar, the cumulative probability of each phrase.
    speak: Vec<Vec<f64>>,
    /// For each phrase, the log likelihood under each grammar.
    log_like: Vec<Vec<f64>>,
    /// The child's expectations, if relative clauses follow or precede the noun.
    prior: [Vec<f64>; 2],
    sampler: bool,
}

impl Community {
    fn new(g: &mut Rng, s: &Settings) -> Self {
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
        let undo = if s.own { s.undo_rate.unwrap_or(undo) } else { 0.0 };
        let habit = g.log_between(0.1, 1.0);
        let link = g.log_between(1.0, 10.0);
        let step = g.log_between(1.0, 10.0);
        // Drawn only when used, so that runs without them stay as they were.
        let harmony = if s.harmony { g.log_between(1.0, 10.0) } else { 1.0 };
        let noun_first = if s.noun_first { g.log_between(1.0, 10.0) } else { 1.0 };

        let follow = if s.follow != Follow::Free { g.log_between(1.0, 10.0) } else { 1.0 };

        let pairs = used[0] * used[1] + used[0] * used[2] + used[1] * used[2];
        let p_subset: [f64; 7] = std::array::from_fn(|i| match SUBSETS[i] {
            [a] => (1.0 - two - three) * used[*a as usize],
            [a, b] => two * used[*a as usize] * used[*b as usize] / pairs,
            _ => three,
        });
        let heard = phrases();
        let says = |order: &Order, p: &[u8]| order.iter().filter(|x| p.contains(x)).eq(p.iter()) as u8 as f64;
        let rows: Vec<usize> = (0..N_ORDERS).filter(|&r| s.account.allows(&ORDERS[r].0)).collect();
        let mut speak = Vec::new();
        let mut log_like = vec![Vec::new(); heard.len()];
        for &r in &rows {
            let order = &ORDERS[r].0;
            let undone = s.account.undone(order);
            let mut total = 0.0;
            let mut cumulative = Vec::with_capacity(heard.len());
            for ((sub, p), l) in heard.iter().zip(&mut log_like) {
                let noise = error / (1..=p.len()).product::<usize>() as f64;
                let plain = undone.iter().map(|o| says(o, p)).sum::<f64>() / undone.len() as f64;
                let say = (1.0 - undo) * says(order, p) + undo * plain;
                total += ((1.0 - error) * say + noise) * p_subset[*sub];
                cumulative.push(total);
                // The child allows for errors, but does not know that speakers undo anything.
                l.push(((1.0 - error) * says(order, p) + noise).ln());
            }
            cumulative.iter_mut().for_each(|x| *x /= total);
            speak.push(cumulative);
        }
        let prior = [false, true].map(|rel_before| {
            rows.iter()
                .map(|&r| {
                    let order = &ORDERS[r].0;
                    let mut p = 0.0;
                    if s.habit {
                        // Beta-binomial on the number of modifiers before N.
                        let k = noun(order);
                        let rise = |k: usize| (0..k).map(|j| (habit + j as f64).ln()).sum::<f64>();
                        p += rise(k) + rise(3 - k);
                    }
                    if s.relative.is_some_and(|m| before_noun(order, m as u8) == rel_before) {
                        p += link.ln();
                    }
                    if is_harmonic(order) {
                        p += harmony.ln();
                    }
                    if !before_noun(order, 2) {
                        p += noun_first.ln();
                    }
                    let lifts = match s.follow {
                        Follow::EachStop => s.account.stops(order),
                        Follow::EachWord => s.account.lifted_words(order),
                        _ => s.account.lifts(order),
                    };
                    p -= lifts as f64 * follow.ln();
                    if s.own {
                        p += s.account.preference(r) * step.ln();
                    }
                    p
                })
                .collect()
        });
        Community { rows, n, speak, log_like, prior, sampler: s.sampler }
    }

    /// A child hears a parent and picks a grammar.
    fn child(&self, g: &mut Rng, parent: usize, rel_before: bool, belief: &mut Vec<f64>) -> usize {
        belief.clear();
        belief.extend_from_slice(&self.prior[rel_before as usize]);
        // Count each phrase first: much faster than scoring every phrase as it is heard.
        let mut times = [0u32; 64];
        let speak = &self.speak[parent];
        for _ in 0..self.n {
            let u = g.unit();
            times[speak.partition_point(|&c| c < u).min(speak.len() - 1)] += 1;
        }
        for (&k, l) in times.iter().zip(&self.log_like) {
            if k > 0 {
                belief.iter_mut().zip(l).for_each(|(b, l)| *b += k as f64 * l);
            }
        }
        let noise = if self.sampler { 1.0 } else { 1e-6 };
        belief.iter_mut().for_each(|b| *b -= noise * (-g.unit().ln()).ln());
        (0..belief.len()).max_by(|&a, &b| belief[a].total_cmp(&belief[b])).unwrap()
    }
}

/// Chance that a child picks a grammar at random, so that no order is ever a dead end.
const RESET: f64 = 0.002;

/// One run: the long-run share of each order. Orders the account excludes get 0.
pub fn simulate(seed: u64, s: &Settings) -> Shares {
    let g = &mut Rng::new(seed);
    let c = Community::new(g, s);
    let n = c.rows.len();
    let mut share = [0.0; N_ORDERS];
    let mut belief = Vec::new();
    for (rel_before, weight) in [(false, 1.0 - REL_BEFORE), (true, REL_BEFORE)] {
        let mut t = vec![vec![RESET / n as f64; n]; n];
        for (parent, row) in t.iter_mut().enumerate() {
            for _ in 0..LEARNERS {
                row[c.child(g, parent, rel_before, &mut belief)] += (1.0 - RESET) / LEARNERS as f64;
            }
        }
        let v = stationary(&t);
        let sum: f64 = v.iter().sum();
        for (&r, x) in c.rows.iter().zip(v) {
            share[r] += weight * x / sum;
        }
    }
    share
}

/// Many languages, each with its own random settings, changing one generation at a time.
pub struct World {
    rng: Rng,
    homes: Vec<(Community, bool)>,
    grammar: Vec<usize>,
    /// Row of ORDERS that each language uses now.
    pub now: Vec<u8>,
    pub phrases: f64,
}

impl World {
    /// `start` is a row of ORDERS, or None for a random mix.
    pub fn new(seed: u64, languages: usize, start: Option<usize>, s: &Settings) -> Self {
        let mut rng = Rng::new(seed);
        let homes: Vec<_> = (0..languages)
            .map(|_| {
                let c = Community::new(&mut rng, s);
                (c, rng.unit() < REL_BEFORE)
            })
            .collect();
        let grammar: Vec<usize> = homes
            .iter()
            .map(|(c, _)| {
                let any = (rng.unit() * c.rows.len() as f64) as usize;
                start.and_then(|r| c.rows.iter().position(|&x| x == r)).unwrap_or(any)
            })
            .collect();
        let now = homes.iter().zip(&grammar).map(|((c, _), &k)| c.rows[k] as u8).collect();
        World { rng, homes, grammar, now, phrases: 0.0 }
    }
    pub fn step(&mut self) {
        let mut belief = Vec::new();
        for (((c, rel), k), now) in self.homes.iter().zip(&mut self.grammar).zip(&mut self.now) {
            *k = if self.rng.unit() < RESET {
                (self.rng.unit() * c.rows.len() as f64) as usize
            } else {
                c.child(&mut self.rng, *k, *rel, &mut belief)
            };
            self.phrases += c.n as f64;
            *now = c.rows[*k] as u8;
        }
    }
}

fn ranks(x: &[f64]) -> Vec<f64> {
    x.iter()
        .map(|v| {
            let below = x.iter().filter(|&&y| y < v - 1e-12).count() as f64;
            let tied = x.iter().filter(|&&y| (y - v).abs() <= 1e-12).count() as f64;
            below + (tied + 1.0) / 2.0
        })
        .collect()
}

/// Spearman rank correlation. NaN if either side is constant.
pub fn rank_correlation(a: &[f64], b: &[f64]) -> f64 {
    let (a, b) = (ranks(a), ranks(b));
    let mean = (a.len() as f64 + 1.0) / 2.0;
    let dot = |x: &[f64], y: &[f64]| x.iter().zip(y).map(|(p, q)| (p - mean) * (q - mean)).sum::<f64>();
    dot(&a, &b) / (dot(&a, &a) * dot(&b, &b)).sqrt()
}

/// Simulated and real values for the orders an account allows.
pub fn paired(share: &Shares, account: Account) -> (Vec<f64>, Vec<f64>) {
    (0..N_ORDERS).filter(|&r| account.allows(&ORDERS[r].0)).map(|r| (share[r], ORDERS[r].1)).unzip()
}

/// Share of random shuffles of the real frequencies that fit at least as well.
pub fn shuffle_p(share: &[f64], real: &[f64], shuffles: usize) -> f64 {
    let mut f = real.to_vec();
    let fit = rank_correlation(share, real);
    let g = &mut Rng::new(1);
    let mut hits = 0;
    for _ in 0..shuffles {
        for i in (1..f.len()).rev() {
            f.swap(i, (g.unit() * (i + 1) as f64) as usize);
        }
        hits += (rank_correlation(share, &f) >= fit - 1e-12) as usize;
    }
    (hits + 1) as f64 / (shuffles + 1) as f64
}

/// Plain exports for WebAssembly. A negative number means "random" or "none".
pub mod wasm {
    use super::*;
    use std::ptr::addr_of_mut;
    static mut SETTINGS: Option<Settings> = None;
    static mut SHARE: Shares = [0.0; N_ORDERS];
    static mut WORLD: Option<World> = None;

    // WebAssembly is single-threaded here, so these are never used at the same time.
    fn settings() -> Settings {
        unsafe { (*addr_of_mut!(SETTINGS)).unwrap_or_default() }
    }
    fn share() -> &'static mut Shares {
        unsafe { &mut *addr_of_mut!(SHARE) }
    }
    fn world() -> &'static mut Option<World> {
        unsafe { &mut *addr_of_mut!(WORLD) }
    }

    /// The accounts on the web page: those in ACCOUNTS, but with the one lifting rule in place of the first.
    fn shown(account: u32) -> Account {
        match account {
            0 => Account::OneRule,
            k => ACCOUNTS[k as usize],
        }
    }

    #[no_mangle]
    #[allow(clippy::too_many_arguments)]
    pub extern "C" fn set(account: u32, habit: u32, harmony: u32, noun_first: u32, own: u32, carry_on: u32, relative: i32, sampler: u32, phrases: f64, undo: f64, error: f64) {
        let opt = |x: f64| (x >= 0.0).then_some(x);
        let s = Settings {
            harmony: harmony != 0,
            follow: if carry_on != 0 { Follow::EachStop } else { Follow::Free },
            noun_first: noun_first != 0,
            account: shown(account),
            habit: habit != 0,
            own: own != 0,
            relative: usize::try_from(relative).ok().filter(|&m| m < 3),
            sampler: sampler != 0,
            phrases: opt(phrases),
            undo_rate: opt(undo),
            error_rate: opt(error),
        };
        unsafe { *addr_of_mut!(SETTINGS) = Some(s) }
    }
    #[no_mangle]
    pub extern "C" fn allows(account: u32, row: u32) -> u32 {
        shown(account).allows(&ORDERS[row as usize].0) as u32
    }
    /// 24 shares, one per row of ORDERS.
    #[no_mangle]
    pub extern "C" fn buffer() -> *mut f64 {
        share().as_mut_ptr()
    }
    #[no_mangle]
    pub extern "C" fn run(seed: u32) {
        *share() = simulate(seed as u64, &settings());
    }
    #[no_mangle]
    pub extern "C" fn fit() -> f64 {
        let (a, b) = paired(share(), settings().account);
        rank_correlation(&a, &b)
    }
    #[no_mangle]
    pub extern "C" fn fit_p(shuffles: u32) -> f64 {
        let (a, b) = paired(share(), settings().account);
        shuffle_p(&a, &b, shuffles as usize)
    }
    /// Start a world and return where its languages are stored, one byte each.
    #[no_mangle]
    pub extern "C" fn world_new(seed: u32, languages: u32, start: i32) -> *const u8 {
        *world() = None;
        let w = world().insert(World::new(seed as u64, languages as usize, usize::try_from(start).ok(), &settings()));
        w.now.as_ptr()
    }
    #[no_mangle]
    pub extern "C" fn world_step() {
        if let Some(w) = world() {
            w.step()
        }
    }
    #[no_mangle]
    pub extern "C" fn world_phrases() -> f64 {
        world().as_ref().map_or(0.0, |w| w.phrases)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn lifts_are_counted() {
        let count = |o: Order| (Account::Lifting.lifts(&o), Account::Lifting.lifted_words(&o));
        assert_eq!([[3, 2, 1, 0], [0, 1, 2, 3], [0, 3, 2, 1], [2, 3, 1, 0], [0, 2, 3, 1]].map(|o| Account::Lifting.stops(&o)), [0, 0, 0, 1, 1]);
        assert_eq!([[3, 1, 2, 0], [3, 2, 0, 1], [2, 3, 0, 1]].map(|o| Account::OneRule.stops(&o)), [1, 0, 1]);
        assert_eq!(count([3, 2, 1, 0]), (0, 0)); // N A Num Dem
        assert_eq!(count([0, 1, 2, 3]), (3, 1)); // Dem Num A N: only N is lifted, three times
        assert_eq!(count([0, 1, 3, 2]), (2, 1)); // Dem Num N A: only A is lifted, twice
        assert_eq!(count([0, 2, 3, 1]), (2, 2)); // Dem A N Num: N takes A, and Num takes Dem
        assert_eq!(count([0, 3, 1, 2]), (1, 1)); // Dem N Num A
        assert_eq!(Account::LiftedNoun.lifts(&[0, 2, 1, 3]), 2); // Dem A Num N: A detours, so it is not a lift
    }
}
