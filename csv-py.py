#!/usr/bin/env python3
"""CSV toolkit — query, filter, transform, convert."""
import csv,argparse,json,sys
def main():
    p=argparse.ArgumentParser();p.add_argument("file")
    sub=p.add_subparsers(dest="cmd")
    a=sub.add_parser("cols");a=sub.add_parser("head");a.add_argument("-n",type=int,default=10)
    a=sub.add_parser("to-json");a=sub.add_parser("filter");a.add_argument("expr")
    a=sub.add_parser("select");a.add_argument("columns")
    a=sub.add_parser("sort");a.add_argument("column");a.add_argument("-r","--reverse",action="store_true")
    args=p.parse_args();reader=csv.DictReader(open(args.file));rows=list(reader)
    if args.cmd=="cols": print("\n".join(rows[0].keys()) if rows else "empty")
    elif args.cmd=="head":
        w=csv.DictWriter(sys.stdout,rows[0].keys());w.writeheader()
        for r in rows[:args.n]: w.writerow(r)
    elif args.cmd=="to-json": print(json.dumps(rows,indent=2))
    elif args.cmd=="filter":
        filtered=[r for r in rows if eval(args.expr,{"r":r})]
        print(f"{len(filtered)}/{len(rows)} rows match")
        for r in filtered[:10]: print(r)
    elif args.cmd=="select":
        cols=args.columns.split(",")
        for r in rows: print({c:r.get(c,"") for c in cols})
    elif args.cmd=="sort":
        rows.sort(key=lambda r:r.get(args.column,""),reverse=args.reverse)
        for r in rows[:20]: print(r)
if __name__=="__main__": main()
