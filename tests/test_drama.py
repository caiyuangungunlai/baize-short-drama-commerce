import sys;sys.path.insert(0,'.')
from baize_drama import score,compliance,script,roi
assert score({"price":19.9,"commission_rate":.25,"trend_days":2,"rival_hits":2,"likes":1200})["score"]>=65
assert not compliance("保证赚钱")["ok"]; assert "原创" in script("x"); assert roi(10000,.25,300)["net"]==2200
print("ok")
