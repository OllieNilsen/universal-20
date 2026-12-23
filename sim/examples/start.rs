//! cargo run --release --example start
//! How fast do the languages forget the order they all started with? Lifting and detours, everything on but harmony.
use u20::*;

const LANGUAGES: usize = 1000;
const TIMES: [usize; 8] = [0, 10, 30, 100, 200, 300, 600, 1000];

fn main() {
    let s = Settings { habit: true, noun_first: true, own: true, relative: Some(2), ..Default::default() };
    let mut long = [0.0; N_ORDERS];
    for seed in 0..600 {
        simulate(seed, &s).iter().zip(&mut long).for_each(|(x, m)| *m += x / 600.0);
    }
    // The two commonest orders, a middling one and the rarest.
    let starts = [0usize, 1, 7, 17];
    let next = std::sync::atomic::AtomicUsize::new(0);
    let done = std::sync::Mutex::new(vec![Vec::new(); starts.len()]);
    std::thread::scope(|scope| {
        for _ in 0..std::thread::available_parallelism().map_or(4, |n| n.get()) {
            scope.spawn(|| loop {
                let k = next.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                if k >= starts.len() { break }
                // The same communities for every start; only the first generation differs.
                let mut w = World::new(1, LANGUAGES, Some(starts[k]), &s);
                let mut out = Vec::new();
                for t in 0..=TIMES[7] {
                    if TIMES.contains(&t) {
                        let mut m = [0.0; N_ORDERS];
                        w.now.iter().for_each(|&r| m[r as usize] += 1.0 / LANGUAGES as f64);
                        let (a, b) = paired(&m, Account::Lifting);
                        let off: f64 = m.iter().zip(&long).map(|(x, y)| (x - y).abs()).sum::<f64>() / 2.0;
                        out.push((m[starts[k]], rank_correlation(&a, &b), off));
                    }
                    w.step();
                }
                done.lock().unwrap()[k] = out;
            });
        }
    });
    let (a, b) = paired(&long, Account::Lifting);
    println!("long run: fit {:.2}", rank_correlation(&a, &b));
    println!("generation | still on the starting order, minus its long-run share (mean, worst) | fit (lowest, highest) | % misplaced (mean, worst)");
    let done = done.into_inner().unwrap();
    for (i, t) in TIMES.iter().enumerate() {
        let extra: Vec<f64> = done.iter().zip(&starts).map(|(d, &r)| 100.0 * (d[i].0 - long[r])).collect();
        let fit: Vec<f64> = done.iter().map(|d| d[i].1).collect();
        let off: Vec<f64> = done.iter().map(|d| 100.0 * d[i].2).collect();
        let mean = |x: &[f64]| x.iter().sum::<f64>() / x.len() as f64;
        let max = |x: &[f64]| x.iter().cloned().fold(f64::MIN, f64::max);
        let min = |x: &[f64]| x.iter().cloned().fold(f64::MAX, f64::min);
        println!("{t:6} | {:5.1} {:5.1} | {:.2} {:.2} | {:5.1} {:5.1}", mean(&extra), max(&extra), min(&fit), max(&fit), mean(&off), max(&off));
    }
}
