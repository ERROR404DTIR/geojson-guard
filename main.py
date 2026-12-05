import sys,json
from pathlib import Path
def check(o):
 err=[];features=o.get("features",[]) if o.get("type")=="FeatureCollection" else [o];ids=set()
 def walk(c):
  if isinstance(c,list) and len(c)>=2 and all(isinstance(v,(int,float)) for v in c[:2]):
   if not(-180<=c[0]<=180 and -90<=c[1]<=90):err.append("coordinate out of range")
  elif isinstance(c,list):
   for v in c:walk(v)
  else:err.append("invalid coordinate")
 for i,f in enumerate(features):
  if f.get("type")!="Feature":err.append(f"feature {i}: invalid type");continue
  x=f.get("id")
  if x is not None and x in ids:err.append(f"feature {i}: duplicate id {x}")
  if x is not None:ids.add(x)
  g=f.get("geometry") or {}
  if "coordinates" in g:walk(g["coordinates"])
 return len(features),err
if __name__=="__main__":
 try:n,e=check(json.loads(Path(sys.argv[1]).read_text()));print("Features:",n);print("\n".join(e) if e else "No structural issues.")
 except Exception as x:print(x);raise SystemExit(2)
 raise SystemExit(bool(e))