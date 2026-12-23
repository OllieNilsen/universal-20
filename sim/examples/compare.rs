//! cargo run --release --example compare    (see COMPARISON.md)
use u20::*;

fn main() {
    const RUNS: u64 = 2000;
    let codes = ["L", "M1", "M2", "M3", "A", "C1", "C2", "N1", "N2"];
    let shared: Vec<usize> = (0..N_ORDERS).filter(|&r| Account::FreeBase.allows(&ORDERS[r].0)).collect();
    let real: Shares = ORDERS.map(|o| o.1);
    let real14: Vec<f64> = shared.iter().map(|&r| real[r]).collect();
    println!("account  own ingredient  over 14 (p)      over 24   real top two = 0.35 of 24; simulated");
    std::thread::scope(|scope| {
        let jobs: Vec<_> = [true, false]
            .into_iter()
            .flat_map(|own| ACCOUNTS.into_iter().zip(codes).map(move |(a, c)| (a, c, own)))
            .map(|(account, code, own)| {
                let (shared, real14) = (&shared, &real14);
                scope.spawn(move || {
                    let s = Settings { account, own, habit: true, relative: Some(2), ..Default::default() };
                    let mut m = [0.0; N_ORDERS];
                    for seed in 0..RUNS {
                        simulate(seed, &s).iter().zip(&mut m).for_each(|(x, m)| *m += x / RUNS as f64);
                    }
                    let m14: Vec<f64> = shared.iter().map(|&r| m[r]).collect();
                    let line = format!(
                        "{code:8} {:14}  {:5.2} ({:.4})   {:5.2}     {:.2}",
                        if own { "yes" } else { "no" },
                        rank_correlation(&m14, real14),
                        shuffle_p(&m14, real14, 20000),
                        rank_correlation(&m, &real),
                        m[0] + m[1]
                    );
                    (line, m)
                })
            })
            .collect();
        let done: Vec<_> = jobs.into_iter().map(|j| j.join().unwrap()).collect();
        done.iter().for_each(|(l, _)| println!("{l}"));
        println!("\nshare %          real   {}", codes.map(|c| format!("{c:>6}")).join(""));
        let total: f64 = real.iter().sum();
        for r in 0..N_ORDERS {
            let name = ORDERS[r].0.map(|x| ["Dem", "Num", "A", "N"][x as usize]).join(" ");
            let cells: String = (0..codes.len()).map(|k| format!("{:6.2}", 100.0 * done[k].1[r])).collect();
            println!("{name:15} {:5.1}   {cells}", 100.0 * real[r] / total);
        }
    });
}
