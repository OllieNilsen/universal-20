//! cargo run --release --example lifts
//! A cost for lifting, counted by lift, by lifted word or by stop, against a cost for adjectives before the noun alone.
//! Give the number of runs as an argument (400 if none), then the accounts, for example L16,A.
use u20::*;

fn main() {
    let runs: u64 = std::env::args().nth(1).map_or(400, |x| x.parse().unwrap());
    let shared: Vec<usize> = (0..N_ORDERS).filter(|&r| Account::FreeBase.allows(&ORDERS[r].0)).collect();
    let total: f64 = ORDERS.iter().map(|o| o.1).sum();
    let mut jobs = Vec::new();
    for (account, name) in [(Account::LiftedNoun, "L17"), (Account::Lifting, "L16"), (Account::FreeBase, "A"), (Account::StackAfterNoun, "L14"), (Account::OneBase, "C1"), (Account::AnythingNested, "N2")] {
        for (habit, relative) in [(false, None), (true, None), (true, Some(2)), (false, Some(2))] {
            for (follow, noun_first) in [(Follow::Free, false), (Follow::EachLift, false), (Follow::EachWord, false), (Follow::EachStop, false), (Follow::Free, true), (Follow::EachStop, true)] {
                jobs.push((name, Settings { account, own: true, habit, relative, follow, noun_first, ..Default::default() }));
            }
        }
    }
    if let Some(only) = std::env::args().nth(2) {
        jobs.retain(|(name, s)| only.split(',').any(|o| o == *name) && (s.follow == Follow::EachStop || std::env::args().nth(3).is_none()));
    }
    let next = std::sync::atomic::AtomicUsize::new(0);
    let lines = std::sync::Mutex::new(vec![String::new(); jobs.len()]);
    std::thread::scope(|scope| {
        for _ in 0..std::thread::available_parallelism().map_or(4, |n| n.get()) {
            scope.spawn(|| loop {
                let j = next.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
                let Some((name, s)) = jobs.get(j) else { break };
                let mut m = [0.0; N_ORDERS];
                for seed in 0..runs {
                    simulate(seed, s).iter().zip(&mut m).for_each(|(x, m)| *m += x / runs as f64);
                }
                let fit = |rows: &[usize]| rank_correlation(&rows.iter().map(|&r| m[r]).collect::<Vec<_>>(), &rows.iter().map(|&r| ORDERS[r].1).collect::<Vec<_>>());
                let own: Vec<usize> = (0..N_ORDERS).filter(|&r| s.account.allows(&ORDERS[r].0)).collect();
                let off: f64 = (0..N_ORDERS).map(|r| 50.0 * (m[r] - ORDERS[r].1 / total).abs()).sum();
                let yes = |b: bool, t: &'static str| if b { t } else { "" };
                lines.lock().unwrap()[j] = format!("{name:3} {:6}{:9}{:10}{:10}| fit over 14 {:5.2}, over its own orders {:5.2} | misplaced {off:3.0}% | N A Num Dem {:4.1} Dem Num A N {:4.1} Dem N A Num {:4.1}",
                    yes(s.habit, "habit"), yes(s.relative.is_some(), "relative"), match s.follow { Follow::Free => "", Follow::EachLift => "each lift", Follow::EachWord => "each word", Follow::EachStop => "each stop" }, yes(s.noun_first, " adjective"), fit(&shared), fit(&own), 100.0 * m[0], 100.0 * m[1], 100.0 * m[2]);
            });
        }
    });
    println!("{}", lines.into_inner().unwrap().join("\n"));
}
