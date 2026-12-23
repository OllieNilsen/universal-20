//! cargo run --release --example harmony    (see COMPARISON.md, "Giving every account harmony")
use u20::*;

fn main() {
    const RUNS: u64 = 2000;
    let codes = ["L", "M1", "M2", "M3", "A", "C1", "C2", "N1", "N2"];
    let shared: Vec<usize> = (0..N_ORDERS).filter(|&r| Account::FreeBase.allows(&ORDERS[r].0)).collect();
    let real: Vec<f64> = shared.iter().map(|&r| ORDERS[r].1).collect();
    let total: f64 = ORDERS.iter().map(|o| o.1).sum();
    println!("account   without harmony   with harmony   top two (real {:.0}%)", 100.0 * (real[0] + real[1]) / total);
    std::thread::scope(|scope| {
        let jobs: Vec<_> = ACCOUNTS
            .into_iter()
            .zip(codes)
            .map(|(account, code)| {
                let (shared, real) = (&shared, &real);
                scope.spawn(move || {
                    let run = |harmony: bool| {
                        // M3's own ingredient is harmony itself.
                        let own = account != Account::StackHarmonic || !harmony;
                        let s = Settings { account, own, harmony, habit: true, relative: Some(2), ..Default::default() };
                        let mut m = [0.0; N_ORDERS];
                        for seed in 0..RUNS {
                            simulate(seed, &s).iter().zip(&mut m).for_each(|(x, m)| *m += x / RUNS as f64);
                        }
                        (rank_correlation(&shared.iter().map(|&r| m[r]).collect::<Vec<_>>(), real), m)
                    };
                    let ((r0, _), (r1, m)) = (run(false), run(true));
                    (format!("{code:8} {r0:10.2} {r1:16.2} {:14.0}%", 100.0 * (m[0] + m[1])), m)
                })
            })
            .collect();
        let done: Vec<_> = jobs.into_iter().map(|j| j.join().unwrap()).collect();
        done.iter().for_each(|(l, _)| println!("{l}"));
        println!("\norder,{}", codes.join(","));
        for r in 0..N_ORDERS {
            let name = ORDERS[r].0.map(|x| ["Dem", "Num", "A", "N"][x as usize]).join(" ");
            let cells: Vec<String> = done.iter().map(|(_, m)| format!("{:.2}", 100.0 * m[r])).collect();
            println!("{name},{}", cells.join(","));
        }
    });
}
