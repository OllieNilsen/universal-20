use u20::*;

fn mean(s: Settings, runs: u64) -> Shares {
    let mut m = [0.0; N_ORDERS];
    let threads = 4;
    std::thread::scope(|scope| {
        let jobs: Vec<_> = (0..threads)
            .map(|k| scope.spawn(move || (k..runs).step_by(threads as usize).map(|i| simulate(i, &s)).collect::<Vec<_>>()))
            .collect();
        for x in jobs.into_iter().flat_map(|j| j.join().unwrap()) {
            for i in 0..N_ORDERS {
                m[i] += x[i] / runs as f64;
            }
        }
    });
    m
}

#[test]
fn table_matches_the_data_file_in_the_same_order() {
    let csv = std::fs::read_to_string("../data/dryer2018.csv").unwrap();
    let names = ORDERS.map(|(o, _)| o.map(|x| ["Dem", "Num", "A", "N"][x as usize]).join(" "));
    let rows: Vec<(String, f64)> = csv
        .lines()
        .skip(1)
        .map(|l| l.split(',').collect::<Vec<_>>())
        .map(|c| (c[0].to_string(), c[3].parse().unwrap()))
        .collect();
    assert_eq!(rows, names.into_iter().zip(ORDERS.map(|o| o.1)).collect::<Vec<_>>());
}

#[test]
fn undoing_a_detour_restores_nesting() {
    let undone = |o| Account::Lifting.undone(o)[0];
    assert_eq!(undone(&[3, 2, 0, 1]), [3, 2, 1, 0]);
    assert_eq!(undone(&[0, 3, 1, 2]), [0, 3, 2, 1]);
    assert_eq!(undone(&[0, 1, 2, 3]), [0, 1, 2, 3]);
}

#[test]
fn shares_sum_to_one_and_repeat() {
    let s = Settings { habit: true, own: true, relative: Some(2), ..Default::default() };
    let a = simulate(7, &s);
    assert!((a.iter().sum::<f64>() - 1.0).abs() < 1e-9);
    assert_eq!(a, simulate(7, &s));
}

/// The Python and Rust versions use different random numbers, so they agree only within sampling error.
#[test]
fn agrees_with_the_python_version() {
    let all = Settings { habit: true, own: true, relative: Some(2), ..Default::default() };
    for (name, s, python) in [
        ("none", Settings::default(), -0.09),
        ("habit", Settings { habit: true, ..Default::default() }, 0.19),
        ("waiting", Settings { own: true, ..Default::default() }, 0.52),
        ("habit + waiting", Settings { relative: None, ..all }, 0.60),
        ("all three", all, 0.65),
        ("all three, sampler", Settings { sampler: true, ..all }, 0.67),
        ("numeral linked", Settings { relative: Some(1), ..all }, 0.59),
        ("demonstrative linked", Settings { relative: Some(0), ..all }, 0.50),
    ] {
        let m = mean(s, 400);
        let (sim, real) = paired(&m, Account::Lifting);
        let r = rank_correlation(&sim, &real);
        println!("{name:22} {r:.2} (Python {python:.2}), p {:.4}", shuffle_p(&sim, &real, 4000));
        // With no assumptions the shares are nearly equal, so their ranking is mostly noise.
        assert!((r - python).abs() < if name == "none" { 0.35 } else { 0.1 }, "{name}: {r} against {python}");
    }
}

#[test]
fn accounts_allow_the_right_orders() {
    let count = |a: Account| ORDERS.iter().filter(|(o, _)| a.allows(o)).count();
    assert_eq!(ACCOUNTS.map(count), [16, 14, 14, 14, 14, 14, 14, 24, 24]);
    for (o, _) in ORDERS.iter().filter(|(o, _)| Account::FreeBase.allows(o)) {
        assert!(Account::Lifting.allows(o));
        // On the 14 shared orders, undoing a detour and undoing a wait after N are the same thing.
        assert_eq!(Account::Lifting.undone(o), Account::StackAfterNoun.undone(o));
        assert!(Account::FreeBase.undone(o).iter().all(|b| Account::FreeBase.allows(b)));
    }
}

#[test]
fn undoing_movement_restores_the_base() {
    let base = |o| Account::FreeBase.undone(o);
    assert_eq!(base(&[3, 2, 0, 1]), [[0, 1, 3, 2], [0, 3, 2, 1]]); // N A | Dem Num _ or Dem _ Num
    assert_eq!(base(&[2, 3, 0, 1]), [[0, 1, 2, 3], [0, 2, 3, 1]]); // A N | Dem Num _ or Dem _ Num
    assert_eq!(base(&[0, 3, 1, 2]), [[0, 1, 2, 3], [0, 1, 3, 2]]); // Dem N | Num A _ or Num _ A
    assert_eq!(base(&[3, 1, 2, 0]), [[1, 2, 3, 0], [1, 3, 2, 0]]);
    assert_eq!(base(&[3, 0, 2, 1]), [[0, 2, 3, 1], [0, 3, 2, 1]]);
    assert_eq!(base(&[1, 3, 2, 0]), [[1, 3, 2, 0]]); // no movement
}

/// Change is slow, because most children copy their parents. In the end a world of languages settles on the shares that the exact calculation gives.
#[test]
fn a_world_settles_on_the_long_run_shares() {
    let s = Settings { habit: true, own: true, relative: Some(2), phrases: Some(12.0), ..Default::default() };
    let exact = mean(s, 1000);
    let mut w = World::new(3, 3000, Some(1), &s);
    (0..4000).for_each(|_| w.step());
    let mut seen = [0.0; N_ORDERS];
    for _ in 0..200 {
        w.step();
        w.now.iter().for_each(|&r| seen[r as usize] += 1.0 / (200.0 * 3000.0));
    }
    let gap = exact.iter().zip(seen).map(|(a, b)| (a - b).abs()).fold(0.0, f64::max);
    // Each language keeps its own settings, so about 0.01 of sampling error remains per order.
    assert!(gap < 0.03, "largest gap {gap}");
}

/// The one lifting rule and waiting after N allow the same orders, and undoing has the same effect. The web page and COMPARISON.md rely on this.
#[test]
fn one_rule_gives_the_same_as_waiting_after_n() {
    let s = Settings { habit: true, own: true, relative: Some(2), ..Default::default() };
    for seed in 0..5 {
        assert_eq!(simulate(seed, &Settings { account: Account::OneRule, ..s }), simulate(seed, &Settings { account: Account::StackAfterNoun, ..s }));
    }
}
