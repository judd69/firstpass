#!/usr/bin/env python3
import argparse, json, pathlib, sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from firstpass.fetch import fetch_dataset
if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--per-class",type=int,default=500)
    ap.add_argument("--out",default="data/observations.json"); a=ap.parse_args()
    rows=fetch_dataset(a.per_class); p=pathlib.Path(a.out); p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(rows,indent=1)); print(f"wrote {len(rows)} rows -> {p}")
