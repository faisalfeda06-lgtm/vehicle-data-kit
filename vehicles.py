import argparse,json

def validate(spec):
    for k in ("name","power_kw","mass_kg"):
        if k not in spec: raise ValueError(f"Missing {k}")
    if not isinstance(spec["name"],str) or not spec["name"].strip(): raise ValueError("Name required")
    for k in ("power_kw","mass_kg"):
        if isinstance(spec[k],bool) or not isinstance(spec[k],(int,float)) or not 0<spec[k]<1e7: raise ValueError(f"Invalid {k}")
    return spec

def metrics(spec):
    s=validate(spec);return {"name":s["name"],"horsepower":round(s["power_kw"]*1.341022,2),"kw_per_tonne":round(s["power_kw"]*1000/s["mass_kg"],2)}
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("json");a=p.parse_args();print(json.dumps(metrics(json.loads(a.json)),indent=2))
