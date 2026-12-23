//! cargo run --release --example asymmetry
//! Why does N A Num Dem end up more common than Dem Num A N when only harmony, which treats them alike, is on?
use u20::*;

fn main() {
    const RUNS: u64 = 600;
    let real: Vec<f64> = ORDERS.iter().map(|o| o.1).collect();
    let total: f64 = real.iter().sum();
    println!("real shares: N A Num Dem {:.1}%, Dem Num A N {:.1}%\n", 100.0 * real[0] / total, 100.0 * real[1] / total);
    println!("{:22} {:38} {:>11} {:>11} {:>8} {:>5}", "possible orders", "assumptions", "N A Num Dem", "Dem Num A N", "N first*", "fit");
    std::thread::scope(|scope| {
        let mut jobs = Vec::new();
        for (account, name) in [(Account::Lifting, "16 (lifting, detours)"), (Account::FreeBase, "14 (Cinque's)"), (Account::Anything, "all 24")] {
            for bits in 0..8u8 {
                let (harmony, relative, own) = (bits & 4 != 0, bits & 2 != 0, bits & 1 != 0);
                if own && account == Account::Anything {
                    continue;
                }
                let s = Settings { account, harmony, own, relative: relative.then_some(2), ..Default::default() };
                jobs.push(scope.spawn(move || {
                    let mut m = [0.0; N_ORDERS];
                    for seed in 0..RUNS {
                        simulate(seed, &s).iter().zip(&mut m).for_each(|(x, m)| *m += x / RUNS as f64);
                    }
                    let (a, b) = paired(&m, account);
                    let on: Vec<&str> = [(harmony, "harmony"), (relative, "relative clauses"), (own, "waiting")]
                        .into_iter().filter(|x| x.0).map(|x| x.1).collect();
                    let first: f64 = (1..N_ORDERS).filter(|&r| ORDERS[r].0[0] == 3).map(|r| m[r]).sum();
                    format!("{name:22} {:38} {:11.1} {:11.1} {:8.1} {:5.2}", if on.is_empty() { "none".into() } else { on.join(" + ") },
                        100.0 * m[0], 100.0 * m[1], 100.0 * first, rank_correlation(&a, &b))
                }));
            }
        }
        jobs.into_iter().for_each(|j| println!("{}", j.join().unwrap()));
    });
    println!("\n* the other orders that begin with N");
}
