
import json,sys
from .core import DEMO,analyze,metrics
from .grafico import svg
from .server import serve
def main(argv=None):
 argv=list(sys.argv[1:] if argv is None else argv)
 args=[x for x in argv if not x.startswith("--lang")]
 if not args or args[0] in ("-h","--help"):print("usage: ara1598 demo|triage <file.json>|grafico [path]|serve|--version [--lang en|pt|es]");return 0
 cmd=args[0]
 if cmd=="--version":print("ara1598 1.0.0")
 elif cmd=="demo":print(json.dumps(analyze(DEMO),ensure_ascii=False,indent=2))
 elif cmd=="triage":
  with open(args[1],encoding="utf-8") as f:data=json.load(f)
  print(json.dumps(analyze(data),ensure_ascii=False,indent=2))
 elif cmd=="grafico":
  out=svg(metrics(analyze(DEMO)))
  if len(args)>1:
   with open(args[1],"w",encoding="utf-8") as f:f.write(out)
  else:print(out,end="")
 elif cmd=="serve":serve()
 else:print(f"unknown command: {cmd}",file=sys.stderr);return 2
 return 0
if __name__=="__main__":raise SystemExit(main())
