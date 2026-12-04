# Smallest Sweetheart: a tiny companion; reads /input/*.in, writes /output/*.out
import json,os,re,sys
MOODS={"happy":"yay","sad":"sorry","tired":"rest","anxious":"breathe","angry":"vent","excited":"woohoo","lonely":"beside","bored":"game"}
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s) if w!="I" and w[:1].isupper()]
def run(c):
 n=c["name"];m=c["message"]
 mw={w.lower() for w in W(m) if len(w)>=3}
 ul=[h[6:] for h in c["history"] if h.startswith("user: ")]
 cl=[h[11:] for h in c["history"] if h.startswith("companion: ")]
 rec=[]
 for l in ul:
  if any(len(w)>=3 and w.lower() in mw for w in W(l)):
   for x in N(l):
    if x not in rec:rec.append(x)
 seen=set(W(n))
 r=" ".join([n,MOODS[c["mood"]]]+[x for x in rec if x not in seen])
 if cl and [w.lower() for w in W(cl[-1])]==[w.lower() for w in W(r)]:r+=" again"
 rem=[];cur=""
 for x in dict.fromkeys(N(m)):
  if cur and len(cur)+len(x)+1>100:rem.append(cur);cur=x
  else:cur=cur+" "+x if cur else x
 if cur:rem.append(cur)
 return {"reply":r,"remember":rem[:10]}
def main():
 i=os.environ.get("MAKEFUN_INPUT_DIR","/input");o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
 fs=sorted(f for f in os.listdir(i) if f.endswith(".in")) if os.path.isdir(i) else []
 if not fs and len(sys.argv)>1:fs=[os.path.basename(sys.argv[1])];i=os.path.dirname(os.path.abspath(sys.argv[1]))
 os.makedirs(o,exist_ok=True)
 for f in fs:
  c=json.loads(open(os.path.join(i,f),encoding="utf-8").read().strip().splitlines()[0])
  open(os.path.join(o,f[:-3]+".out"),"w",encoding="utf-8").write(json.dumps(run(c),ensure_ascii=False)+"\n")
main()
