//! cargo run --release --example page [runs]
//! Numbers quoted on the web page for the one lifting rule: the baseline, and harmony alone.
use u20::*;

fn main() {
    let runs: u64 = std::env::args().nth(1).map_or(600, |x| x.parse().unwrap());
    for (name, harmony) in [("baseline", false), ("harmony", true)] {
        let s = Settings { account: Account::OneRule, harmony, ..Default::default() };
        let mut m = [0.0; N_ORDERS];
        (0..runs).for_each(|seed| simulate(seed, &s).iter().zip(&mut m).for_each(|(x, m)| *m += 100.0 * x / runs as f64));
        let on: Vec<f64> = m.iter().copied().filter(|&x| x > 0.0).collect();
        println!("{name}: {:.1} to {:.1}; N A Num Dem {:.1}, Dem Num A N {:.1}", on.iter().copied().fold(f64::MAX, f64::min), on.iter().copied().fold(0.0, f64::max), m[0], m[1]);
    }
}
