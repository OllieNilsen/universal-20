//! cargo run --release --example phrases
//! What if every child hears the same number of phrases? Habit, noun before adjective, relative clauses, own ingredient.
use u20::*;

const RUNS: u64 = 400;

fn main() {
    let shared: Vec<usize> = (0..N_ORDERS).filter(|&r| Account::FreeBase.allows(&ORDERS[r].0)).collect();
    let real: Vec<f64> = shared.iter().map(|&r| ORDERS[r].1).collect();
    let jobs: Vec<(Account, &str, Option<f64>)> = [(Account::Lifting, "Lifting and detours"), (Account::FreeBase, "Abels and Neeleman"), (Account::AnythingNested, "No grammar")]
        .into_iter().flat_map(|(a, n)| [Some(5.0), Some(10.0), Some(20.0), Some(50.0), Some(100.0), Some(300.0), None].map(|p| (a, n, p))).collect();
    let next = std::sync::atomic::AtomicUsize::new(0);
    let lines = std::sync::Mutex::new(vec![String::new(); jobs.len()]);
    std::thread::scope(|scope| {
        for _ in 0..std::thread::available_parallelism().map_or(4, |n| n.get()) {
            scope.spawn(|| loop {
                let j = next.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                let Some(&(account, name, phrases)) = jobs.get(j) else { break };
                let s = Settings { account, phrases, habit: true, noun_first: true, own: true, relative: Some(2), ..Default::default() };
                let mut half = [[0.0; N_ORDERS]; 2];
                for seed in 0..RUNS {
                    let h = &mut half[(seed % 2) as usize];
                    simulate(seed, &s).iter().zip(h.iter_mut()).for_each(|(x, m)| *m += 100.0 * x / RUNS as f64);
                }
                let m: [f64; N_ORDERS] = std::array::from_fn(|i| half[0][i] + half[1][i]);
                let fit = |m: &[f64; N_ORDERS]| rank_correlation(&shared.iter().map(|&r| m[r]).collect::<Vec<_>>(), &real);
                lines.lock().unwrap()[j] = format!("{name:20} {:>8} | fit {:.2} (halves {:.2}, {:.2}) | N A Num Dem {:4.1}, Dem Num A N {:4.1}, N Num Dem A {:4.1}",
                    phrases.map_or("5 to 300".into(), |p| p.to_string()), fit(&m), fit(&half[0]), fit(&half[1]), m[0], m[1], m[17]);
            });
        }
    });
    println!("{}", lines.into_inner().unwrap().join("\n"));
}
