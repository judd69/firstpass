import math
from datetime import datetime

def _f(v, default=0.0):
    try: return float(v)
    except (TypeError, ValueError): return default

def duration_minutes(obs):
    try:
        s=datetime.fromisoformat(obs["start"].replace("Z","+00:00"))
        e=datetime.fromisoformat(obs["end"].replace("Z","+00:00"))
        return max(0.0,(e-s).total_seconds()/60.0)
    except Exception: return 0.0

def azimuth_sweep(obs):
    rise,set_=_f(obs.get("rise_azimuth")),_f(obs.get("set_azimuth"))
    return abs((set_-rise+180)%360-180)

def base_features(obs):
    """Geometry/transmitter features known before a pass. No outcome leakage."""
    try: hour=datetime.fromisoformat(obs["start"].replace("Z","+00:00")).hour
    except Exception: hour=0
    freq=_f(obs.get("transmitter_downlink_low") or obs.get("center_frequency"))
    baud=_f(obs.get("transmitter_baud"))
    return {
        "max_altitude": _f(obs.get("max_altitude")),
        "duration_min": duration_minutes(obs),
        "azimuth_sweep": azimuth_sweep(obs),
        "station_lat": _f(obs.get("station_lat")),
        "station_lng": _f(obs.get("station_lng")),
        "station_alt": _f(obs.get("station_alt")),
        "log_freq_mhz": math.log10(freq/1e6) if freq>0 else 0.0,
        "log_baud": math.log10(baud) if baud>0 else 0.0,
        "hour_sin": math.sin(2*math.pi*hour/24),
        "hour_cos": math.cos(2*math.pi*hour/24),
        "mode": str(obs.get("transmitter_mode") or "unknown"),
    }

def label(obs):
    if obs.get("status")=="good": return 1
    if obs.get("status")=="bad": return 0
    return None
