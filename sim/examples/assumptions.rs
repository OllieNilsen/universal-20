//! cargo run --release --example assumptions > ../data/assumptions.csv    (about 20 minutes on four processors)
//! Every combination of five assumptions, for every account. See COMPARISON.md.
use std::sync::{atomic::{AtomicUsize, Ordering}, Mutex};
use u20::*;

const RUNS: u64 = 2000;

fn main() {
    let shared: Vec<usize> = (0..N_ORDERS).filter(|&r| Account::FreeBase.allows(&ORDERS[r].0)).collect();
    let real = ORDERS.map(|o| o.1);
    let real14: Vec<f64> = shared.iter().map(|&r| real[r]).collect();
    let mut cells = Vec::new();
    for on in 0..16u32 {
        for (name, account) in [("L", Account::Lifting), ("14", Account::FreeBase), ("24", Account::Anything)] {
            cells.push((name, account, on, false));
        }
        for (name, account) in [
            ("L", Account::Lifting), ("M1", Account::StackAfterNoun), ("M2", Account::StackAnywhere),
            ("A", Account::FreeBase), ("C1", Account::OneBase), ("C2", Account::Markedness), ("N2", Account::AnythingNested),
        ] {
            cells.push((name, account, on, true));
        }
    }
    let (next, lines) = (AtomicUsize::new(0), Mutex::new(vec![String::new(); cells.len()]));
    std::thread::scope(|scope| {
        for _ in 0..std::thread::available_parallelism().map_or(4, |n| n.get()) {
            scope.spawn(|| loop {
                let i = next.fetch_add(1, Ordering::Relaxed);
                let Some(&(name, account, on, own)) = cells.get(i) else { break };
                let has = |bit: u32| on >> bit & 1 == 1;
                let s = Settings {
                    account, own, habit: has(0), harmony: has(1), noun_first: has(2),
                    relative: has(3).then_some(2), ..Default::default()
                };
                let mut m = [0.0; N_ORDERS];
                for seed in 0..RUNS {
                    simulate(seed, &s).iter().zip(&mut m).for_each(|(x, m)| *m += x / RUNS as f64);
                }
                let m14: Vec<f64> = shared.iter().map(|&r| m[r]).collect();
                let flags = (0..4).map(|b| (has(b) as u8).to_string()).collect::<Vec<_>>().join(",");
                let shares = m.map(|x| format!("{x:.5}")).join(",");
                lines.lock().unwrap()[i] = format!(
                    "{name},{flags},{},{:.3},{:.3},{shares}",
                    own as u8, rank_correlation(&m14, &real14), rank_correlation(&m, &real)
                );
            });
        }
    });
    let names = ORDERS.map(|(o, _)| o.map(|x| ["Dem", "Num", "A", "N"][x as usize]).join(" ")).join(",");
    println!("account,habit,harmony,noun_first,relative,own,fit14,fit24,{names}");
    lines.into_inner().unwrap().iter().for_each(|l| println!("{l}"));
}
