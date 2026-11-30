import os,json,random
from pathlib import Path
flag=os.environ.get("FLAG","nanoCTF{configure_NANOCTF_FLAG}")
# Split flag into ordered fragments, then deliberately shuffle event arrival order.
frags=[flag[i:i+4] for i in range(0,len(flag),4)]
base=1796000000000
events=[]
for i,frag in enumerate(frags):
 offset=[1200,-850,430,-1600,700][i%5]
 corrected=base+i*1733
 events.append({"host":f"relay-{i%3+1}","timestamp_ms":corrected+offset,"clock_offset_ms":offset,"fragment":frag})
random.Random(271828).shuffle(events)
out=Path("dist"); out.mkdir(exist_ok=True)
(out/"clockwork.json").write_text(json.dumps({"source":"relay-monitor","events":events},indent=2)+"\n")
