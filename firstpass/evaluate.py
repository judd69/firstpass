import collections
from .features import base_features, label
from .model import LogisticRegression, metrics, station_split

NUMERIC=["max_altitude","duration_min","azimuth_sweep","station_lat","station_lng",
"station_alt","log_freq_mhz","log_baud","hour_sin","hour_cos"]

def vectorise(rows, modes):
    X=[]
    for r in rows:
        f=base_features(r)
        X.append([f[k] for k in NUMERIC]+[1.0 if f["mode"]==m else 0.0 for m in modes])
    return X

def evaluate(rows):
    rows=[r for r in rows if label(r) is not None]
    train,test,test_stations=station_split(rows)
    modes=[m for m,_ in collections.Counter(base_features(r)["mode"] for r in train).most_common(8)]
    ytr=[label(r) for r in train]; yte=[label(r) for r in test]
    geo=LogisticRegression().fit([[base_features(r)["max_altitude"]] for r in train],ytr)
    ml=LogisticRegression().fit(vectorise(train,modes),ytr)
    global NUMERIC
    saved=NUMERIC; NUMERIC=[n for n in saved if not n.startswith("station_")]
    try:
        abl=LogisticRegression().fit(vectorise(train,modes),ytr)
        abl_metrics=metrics(yte,abl.predict_proba(vectorise(test,modes)))
    finally:
        NUMERIC=saved
    return {
        "dataset_rows":len(rows),"train_rows":len(train),"test_rows":len(test),
        "train_stations":len({r["ground_station"] for r in train}),
        "held_out_stations":len(test_stations),
        "geometry_baseline_max_altitude_only":metrics(yte,geo.predict_proba([[base_features(r)["max_altitude"]] for r in test])),
        "firstpass_ml":metrics(yte,ml.predict_proba(vectorise(test,modes))),
        "ablation_no_station_location":abl_metrics,
        "modes_one_hot":modes,
        "note":"Held-out-station split (seed 42). Balanced good/bad fetch; positive_rate is not the network base rate.",
    }
