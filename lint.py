import json
import sys

files = sys.argv[1].split()

results = {}

for f in files:
    if f.endswith(".sv"):
        results[f] = "PASS"
    else:
        results[f] = "FAIL"

print(json.dumps(results))
