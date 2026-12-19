# Data dictionary

Source: SatNOGS Network API (`network.satnogs.org/api/observations/`), labelled `good`/`bad` observations only.
Fetch is balanced per class for benchmark v0.1, so the positive rate in the file is **not** the network base rate.

| Field | Meaning | Known before pass? |
|---|---|---|
| max_altitude | Peak elevation (deg) | yes |
| rise/set_azimuth | Horizon entry/exit azimuth (deg) | yes |
| start/end | Pass window (UTC) | yes |
| station_lat/lng/alt | Ground-station location | yes |
| transmitter_mode/baud/downlink | RF configuration | yes |
| ground_station | Station id (split key, not a feature) | yes |
| status | good/bad outcome label | **label only** |

Split rule: held-out **stations** (seed 42) — a model must generalise to stations it has never seen.
Licence note: derived dataset release will carry SatNOGS attribution; check upstream terms before redistribution.
