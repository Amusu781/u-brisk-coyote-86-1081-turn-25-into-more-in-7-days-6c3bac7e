import os
import shutil

ENTRY = "$25 buys five working $5 thrift-store blenders; list each at $25 on Facebook Marketplace today, sell three by Sunday, relist unsold at $15 Monday \u2014 target $75."

OUT = os.environ.get("MAKEFUN_OUT", "/output")
os.makedirs(OUT, exist_ok=True)
for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.remove(path)

assert 1 <= len(ENTRY) <= 240, "entry must be 1-240 characters"
assert ENTRY.strip(), "entry must not be only whitespace"
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
