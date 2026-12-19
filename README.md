# FIRSTPASS

**The open intelligence layer for Earth's ground stations.**
Predict every satellite pass before it happens, explain why it will fail, and schedule the network that never sleeps.

A satellite pass is a few minutes of contact between a spacecraft and a ground station. Networks like [SatNOGS](https://satnogs.org/) schedule thousands of them a day — and a large share fail. Geometry alone does not explain why: in our first live sample, failed passes had *higher* median peak altitude than successful ones. FIRSTPASS learns what actually decides success, in the open: a public benchmark, a reproducible model, and (next) an RF digital twin built with NVIDIA Sionna.

## First results (benchmark v0.1, 20 Dec 2026)

999 labelled SatNOGS observations (balanced good/bad fetch), scored on **22 held-out ground stations** the model never saw in training (160 test passes):

| Model | AUC | Accuracy | Log loss | Brier |
|---|---|---|---|---|
| Geometry baseline (max altitude only) | 0.353 | 0.419 | 0.730 | 0.268 |
| **FIRSTPASS ML** | **0.931** | **0.863** | **0.316** | **0.103** |
| Ablation: no station location | 0.892 | 0.863 | 0.363 | 0.114 |
| Website demo model (no time-of-day) | 0.857 | 0.788 | 0.474 | 0.154 |

**Try it in the browser:** https://judd69.github.io/firstpass/#predictor — describe a pass (altitude, duration, mode, frequency, station) and get a probability with the strongest factors explained. It runs entirely client-side using the exported weights in [results/web-model.json](results/web-model.json), with time-of-day features removed: they may partly reflect snapshot sampling rather than physics, which is why the demo scores 0.857 AUC instead of 0.931. Sample buttons load four real passes, including one at 89° that failed and one at 7° that succeeded.

Honest caveats: balanced fetch (not the network base rate), one snapshot in time, recent passes only, station concentration is high, and time-of-day features in the full model need a time-split check in v0.2 before the 0.931 is trusted at face value. The signal is real but early — see [BENCHMARK.md](BENCHMARK.md) for rules and [docs/data-dictionary.md](docs/data-dictionary.md) for fields. Full numbers: [results/results.json](results/results.json).

## Quickstart (zero dependencies, Python ≥ 3.10)

```bash
python3 scripts/fetch_dataset.py --per-class 500   # SatNOGS Network API -> data/observations.json
python3 scripts/train.py                            # held-out-station evaluation -> results/results.json
python3 -m unittest discover -s tests -v            # 6 tests
```

## Roadmap

1. **Benchmark v0.1** — dataset, baseline, leaderboard (this release)
2. **Versioned dataset + DOI** (Zenodo), data dictionary, leaderboard entries by PR
3. **Sionna RF twin** — ray-traced station horizon explaining failures ML alone cannot
4. **SatNOGS 2.0 RFC** — scheduling intelligence upstream while the design is open
5. **6G NTN scheduling** — the same brain for non-terrestrial networks

## Cite

See [CITATION.cff](CITATION.cff). Built by [Jude Davies](https://github.com/judd69), Mumbai. Data: SatNOGS Network (Libre Space Foundation community) — attribution required; check upstream terms before redistributing derived data.

MIT licence.
