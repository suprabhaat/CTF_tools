import json,sys
p=sys.argv[1] if len(sys.argv)>1 else "dist/clockwork.json"
d=json.load(open(p))
events=sorted(d["events"],key=lambda e:e["timestamp_ms"]-e["clock_offset_ms"])
print("".join(e["fragment"] for e in events))
