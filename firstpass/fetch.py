import json, re, urllib.request, urllib.parse
API="https://network.satnogs.org/api/observations/"
KEEP=["id","start","end","ground_station","station_name","station_lat","station_lng","station_alt",
"norad_cat_id","status","rise_azimuth","set_azimuth","max_altitude","center_frequency",
"transmitter_mode","transmitter_baud","transmitter_downlink_low"]

def fetch_status(status, limit=500):
    """Fetch labelled SatNOGS observations (good/bad), newest first, cursor pagination."""
    out=[]
    url=API+"?"+urllib.parse.urlencode({"format":"json","status":status})
    while url and len(out)<limit:
        req=urllib.request.Request(url, headers={"User-Agent":"FIRSTPASS/0.1 (+https://github.com/judd69/firstpass)"})
        with urllib.request.urlopen(req, timeout=60) as r:
            batch=json.load(r); link=r.headers.get("Link","")
        if not batch: break
        out.extend({k:o.get(k) for k in KEEP} for o in batch)
        m=re.search(r'<([^>]+)>;\s*rel="next"', link)
        url=m.group(1) if m else None
    return out[:limit]

def fetch_dataset(per_class=500):
    rows=fetch_status("good",per_class)+fetch_status("bad",per_class)
    rows.sort(key=lambda o:o["start"], reverse=True)
    return rows
