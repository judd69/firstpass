import math, random

def sigmoid(z):
    return 1/(1+math.exp(-max(-35,min(35,z))))

class LogisticRegression:
    """Zero-dependency logistic regression (full-batch gradient descent)."""
    def __init__(self, lr=0.5, epochs=600, l2=1e-3):
        self.lr,self.epochs,self.l2=lr,epochs,l2
        self.w=[]; self.b=0.0; self.mean=[]; self.std=[]
    def fit(self,X,y):
        n,d=len(X),len(X[0])
        self.mean=[sum(r[j] for r in X)/n for j in range(d)]
        self.std=[(sum((r[j]-self.mean[j])**2 for r in X)/n)**0.5 or 1.0 for j in range(d)]
        Z=[[(r[j]-self.mean[j])/self.std[j] for j in range(d)] for r in X]
        self.w=[0.0]*d; self.b=0.0
        for _ in range(self.epochs):
            gw=[0.0]*d; gb=0.0
            for zi,yi in zip(Z,y):
                p=sigmoid(sum(w*z for w,z in zip(self.w,zi))+self.b); e=p-yi
                for j in range(d): gw[j]+=e*zi[j]
                gb+=e
            for j in range(d): self.w[j]-=self.lr*(gw[j]/n+self.l2*self.w[j])
            self.b-=self.lr*gb/n
        return self
    def predict_proba(self,X):
        return [sigmoid(sum(w*(r[j]-self.mean[j])/self.std[j] for j,w in enumerate(self.w))+self.b) for r in X]

def auc(y,p):
    pos=[pi for yi,pi in zip(y,p) if yi==1]; neg=[pi for yi,pi in zip(y,p) if yi==0]
    if not pos or not neg: return None
    wins=sum(1.0 if a>b else 0.5 if a==b else 0.0 for a in pos for b in neg)
    return wins/(len(pos)*len(neg))

def metrics(y,p):
    eps=1e-12
    return {
        "n":len(y),"positive_rate":round(sum(y)/len(y),4),
        "accuracy":round(sum(1 for yi,pi in zip(y,p) if (pi>=0.5)==bool(yi))/len(y),4),
        "auc":round(auc(y,p),4) if auc(y,p) is not None else None,
        "log_loss":round(-sum(yi*math.log(max(pi,eps))+(1-yi)*math.log(max(1-pi,eps)) for yi,pi in zip(y,p))/len(y),4),
        "brier":round(sum((pi-yi)**2 for yi,pi in zip(y,p))/len(y),4),
    }

def station_split(rows, test_fraction=0.25, seed=42):
    """Held-out-station split: no station appears in both train and test."""
    stations=sorted({r["ground_station"] for r in rows})
    rng=random.Random(seed); rng.shuffle(stations)
    test=set(stations[:max(1,int(len(stations)*test_fraction))])
    return ([r for r in rows if r["ground_station"] not in test],
            [r for r in rows if r["ground_station"] in test], sorted(test))
