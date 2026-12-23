//! cargo run --release --example baseline
//! With every assumption off, how equal are the orders?
use u20::*;

fn main() {
    const RUNS: u64 = 600;
    std::thread::scope(|scope| {
        let jobs: Vec<_> = [(Account::Lifting, "16"), (Account::FreeBase, "14"), (Account::Anything, "24")]
            .into_iter()
            .map(|(account, name)| {
                scope.spawn(move || {
                    let s = Settings { account, ..Default::default() };
                    let mut m = [0.0; N_ORDERS];
                    for seed in 0..RUNS {
                        simulate(seed, &s).iter().zip(&mut m).for_each(|(x, m)| *m += 100.0 * x / RUNS as f64);
                    }
                    let mut out: Vec<(f64, String)> = (0..N_ORDERS).filter(|&r| account.allows(&ORDERS[r].0))
                        .map(|r| (m[r], ORDERS[r].0.map(|x| ["Dem", "Num", "A", "N"][x as usize]).join(" "))).collect();
                    out.sort_by(|a, b| b.0.total_cmp(&a.0));
                    format!("{name} orders, equal would be {:.1}%: {}", 100.0 / out.len() as f64,
                        out.iter().map(|(x, o)| format!("{o} {x:.1}")).collect::<Vec<_>>().join(", "))
                })
            })
            .collect();
        jobs.into_iter().for_each(|j| println!("{}", j.join().unwrap()));
    });
}
