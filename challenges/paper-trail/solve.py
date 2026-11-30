import re,sys
p=sys.argv[1] if len(sys.argv)>1 else "dist/paper-trail.pdf"
b=open(p,"rb").read()
m=re.search(rb"/Subject\s*\((.*?)\)",b,re.S)
if not m: raise SystemExit("Subject metadata not found")
print(m.group(1).decode("latin1").replace(r"\(","(").replace(r"\)",")").replace(r"\\","\\"))
