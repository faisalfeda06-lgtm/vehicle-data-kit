from vehicles import metrics,validate
assert metrics(dict(name="Demo",power_kw=120,mass_kg=1500))["kw_per_tonne"]==80
try:validate(dict(name="X",power_kw=0,mass_kg=1000))
except ValueError:pass
else:raise AssertionError("zero power accepted")
