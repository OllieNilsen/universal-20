//! cargo run --release --example one_rule [runs]
//! The assumptions about learning, with the grammar of ONE_RULE.md (14 orders). p: 20,000 shuffles.
use u20::*;

fn main() {
    let runs: u64 = std::env::args().nth(1).map_or(1000, |x| x.parse().unwrap());
    let rows: Vec<usize> = (0..N_ORDERS).filter(|&r| Account::OneRule.allows(&ORDERS[r].0)).collect();
    let real: Vec<f64> = rows.iter().map(|&r| ORDERS[r].1).collect();
    let base = Settings { account: Account::OneRule, ..Default::default() };
    let stop = Follow::EachStop;
    let jobs = [
        ("none", base),
        ("habit", Settings { habit: true, ..base }),
        ("undoing", Settings { own: true, ..base }),
        ("habit, undoing", Settings { habit: true, own: true, ..base }),
        ("habit, undoing, relative clauses", Settings { habit: true, own: true, relative: Some(2), ..base }),
        ("carrying on", Settings { follow: stop, ..base }),
        ("carrying on, undoing", Settings { follow: stop, own: true, ..base }),
        ("carrying on, undoing, habit", Settings { follow: stop, own: true, habit: true, ..base }),
        ("carrying on, undoing, relative clauses", Settings { follow: stop, own: true, relative: Some(2), ..base }),
        ("carrying on, undoing, noun before adjective", Settings { follow: stop, own: true, noun_first: true, ..base }),
        ("all but harmony", Settings { follow: stop, own: true, noun_first: true, relative: Some(2), habit: true, ..base }),
        ("all but harmony and habit", Settings { follow: stop, own: true, noun_first: true, relative: Some(2), ..base }),
        ("every lift costs, undoing", Settings { follow: Follow::EachLift, own: true, ..base }),
        ("harmony, undoing", Settings { harmony: true, own: true, ..base }),
    ];
    let next = std::sync::atomic::AtomicUsize::new(0);
    let lines = std::sync::Mutex::new(vec![String::new(); jobs.len()]);
    std::thread::scope(|scope| {
        for _ in 0..std::thread::available_parallelism().map_or(4, |n| n.get()) {
            scope.spawn(|| loop {
                let j = next.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                let Some((name, s)) = jobs.get(j) else { break };
                let mut half = [[0.0; N_ORDERS]; 2];
                for seed in 0..runs {
                    simulate(seed, s).iter().zip(&mut half[(seed % 2) as usize]).for_each(|(x, m)| *m += x / runs as f64);
                }
                let m: Vec<f64> = rows.iter().map(|&r| half[0][r] + half[1][r]).collect();
                let part = |h: usize| rank_correlation(&rows.iter().map(|&r| half[h][r]).collect::<Vec<_>>(), &real);
                let shares = rows.iter().zip(&m).map(|(&r, x)| format!("{} {:.1}", ORDERS[r].0.map(|x| ["D", "U", "A", "N"][x as usize]).concat(), 100.0 * x)).collect::<Vec<_>>().join(" ");
                lines.lock().unwrap()[j] = format!("{name:45} {:5.2} (halves {:.2}, {:.2}) p {:.4} | {shares}", rank_correlation(&m, &real), part(0), part(1), shuffle_p(&m, &real, 20000));
            });
        }
    });
    println!("{}", lines.into_inner().unwrap().join("\n"));
}
