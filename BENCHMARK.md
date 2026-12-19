# FIRSTPASS Benchmark v0.1

Task: predict, before it happens, whether a scheduled satellite pass will succeed (`good`) or fail (`bad`).

Rules: features must be knowable before the pass; splits are by held-out ground station; report AUC, log loss and Brier, not accuracy alone; state fetch balance and date.

Baselines: (1) geometry-only logistic regression on max altitude. (2) FIRSTPASS ML: geometry + duration + azimuth sweep + station location + RF mode/frequency/baud + UTC hour.

Leaderboard entries: open a PR adding your method, code link and held-out-station metrics to `results/`.
