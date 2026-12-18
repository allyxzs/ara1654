
import json,sys
from .core import compute, DEMO, SERIES
from .server import serve
CHART='<svg xmlns="http://www.w3.org/2000/svg" width="760" height="360" viewBox="0 0 760 360"><rect width="760" height="360" fill="#0b0e16"/><text x="36" y="42" fill="#f4f6fb" font-family="sans-serif" font-size="24" font-weight="bold">ARA 1654 — Biotechnology Notebook</text><rect x="60" y="254" width="64" height="46" rx="10" fill="#fb923c"/><text x="92" y="246" text-anchor="middle" fill="#e8ecf5" font-size="15">2.1</text><text x="92" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">12h</text><rect x="165" y="195" width="64" height="105" rx="10" fill="#fb923c"/><text x="197" y="187" text-anchor="middle" fill="#e8ecf5" font-size="15">4.8</text><text x="197" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">24h</text><rect x="270" y="143" width="64" height="157" rx="10" fill="#fb923c"/><text x="302" y="135" text-anchor="middle" fill="#e8ecf5" font-size="15">7.2</text><text x="302" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">36h</text><rect x="375" y="104" width="64" height="196" rx="10" fill="#fb923c"/><text x="407" y="96" text-anchor="middle" fill="#e8ecf5" font-size="15">9.0</text><text x="407" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">48h</text><rect x="480" y="73" width="64" height="227" rx="10" fill="#fb923c"/><text x="512" y="65" text-anchor="middle" fill="#e8ecf5" font-size="15">10.4</text><text x="512" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">72h</text><rect x="585" y="60" width="64" height="240" rx="10" fill="#fb923c"/><text x="617" y="52" text-anchor="middle" fill="#e8ecf5" font-size="15">11.0</text><text x="617" y="326" text-anchor="middle" fill="#aeb8cb" font-size="13">96h</text></svg>\n'
def main(argv=None):
    args=[x for x in (argv or sys.argv[1:]) if not x.startswith("--lang")]
    # drop --lang value if present
    raw=argv or sys.argv[1:]; args=[]; skip=False
    for x in raw:
        if skip: skip=False; continue
        if x=="--lang": skip=True; continue
        if x.startswith("--lang="): continue
        args.append(x)
    if not args or args[0]=="demo": print(json.dumps(compute(DEMO),indent=2,ensure_ascii=False)); return 0
    if args[0]=="--version": print("ara1654 1.0.0"); return 0
    if args[0]=="serve": serve(); return 0
    if args[0]=="grafico":
        if len(args)>1: open(args[1],"w").write(CHART)
        else: sys.stdout.write(CHART)
        return 0
    if args[0]=="ferment":
        data=json.load(open(args[1])) if len(args)>1 else DEMO
        print(json.dumps(compute(data),indent=2,ensure_ascii=False)); return 0
    print("usage: demo | ferment [file.json] | grafico [out.svg] | serve | --version",file=sys.stderr); return 2
if __name__=="__main__": raise SystemExit(main())
