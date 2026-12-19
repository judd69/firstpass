#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from firstpass.evaluate import evaluate
if __name__=="__main__":
    rows=json.loads(pathlib.Path("data/observations.json").read_text())
    res=evaluate(rows); pathlib.Path("results").mkdir(exist_ok=True)
    pathlib.Path("results/results.json").write_text(json.dumps(res,indent=2))
    print(json.dumps(res,indent=2))
