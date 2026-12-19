import sys, pathlib, unittest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from firstpass.features import base_features, label, azimuth_sweep
from firstpass.model import LogisticRegression, auc, station_split
from firstpass.evaluate import evaluate

def obs(i,station,status,alt):
    return {"id":i,"ground_station":station,"status":status,"max_altitude":alt,
    "start":"2026-12-19T10:00:00Z","end":"2026-12-19T10:10:00Z","rise_azimuth":350,
    "set_azimuth":80,"station_lat":19.0,"station_lng":72.8,"station_alt":10,
    "transmitter_downlink_low":437000000,"transmitter_baud":9600,"transmitter_mode":"FM"}

class TestFirstpass(unittest.TestCase):
    def test_label(self):
        self.assertEqual(label(obs(1,1,"good",40)),1); self.assertEqual(label(obs(2,1,"bad",40)),0)
        self.assertIsNone(label(obs(3,1,"future",40)))
    def test_azimuth_wrap(self): self.assertEqual(azimuth_sweep(obs(1,1,"good",40)),90)
    def test_features_no_leakage(self):
        f=base_features(obs(1,1,"good",40)); self.assertNotIn("status",f); self.assertEqual(f["duration_min"],10)
    def test_logistic_learns(self):
        X=[[float(i)] for i in range(20)]; y=[0]*10+[1]*10
        p=LogisticRegression(epochs=300).fit(X,y).predict_proba(X)
        self.assertGreater(auc(y,p),0.95)
    def test_station_split_disjoint(self):
        rows=[obs(i,i%10,"good" if i%2 else "bad",30+i) for i in range(100)]
        tr,te,_=station_split(rows)
        self.assertFalse({r["ground_station"] for r in tr}&{r["ground_station"] for r in te})
    def test_evaluate_shape(self):
        rows=[obs(i,i%20,"good" if i%3 else "bad",20+(i%60)) for i in range(200)]
        r=evaluate(rows); self.assertIn("firstpass_ml",r); self.assertGreater(r["held_out_stations"],0)
if __name__=="__main__": unittest.main()
