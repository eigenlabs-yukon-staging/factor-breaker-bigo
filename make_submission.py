import json,sys
from pathlib import Path
G=("One uniform finite-alphabet Mathlib TM2 machine M computes Nat.minFac on every natural input N, with n = length(Computability.encodeNat N), "
   "and there are constants K>0 and n0>=16 independent of N and n with T_M(n) <= 2^{K * n^a * (log2 n)^b * (log2 log2 n)^d} for every n >= n0, "
   "where (a,b,d) = (A,B,D), i.e. T_M(n) = 2^{O(EXPR)}.")
def sub(a,b,d,expr,title):
  base=G.replace('(A,B,D)',f'({a},{b},{d})').replace('EXPR',expr)
  fr=lambda s:{'numerator':s.split('/')[0],'denominator':(s.split('/')+['1'])[1]}
  claims=[{'statement':f'{base} Coordinate {nm} = {val}.','score':fr(val),'evidence':['proof.md']} for nm,val in (('a (n_power)',a),('b (log_power)',b),('d (loglog_power)',d))]
  return {'version':1,'title':title,'claims':claims,'experiments':[]}
if len(sys.argv)!=7: sys.exit("usage: make_submission.py OUT A B D EXPRESSION TITLE")
out,a,b,d,expr,title=sys.argv[1:]
Path(out).write_text(json.dumps(sub(a,b,d,expr,title),indent=2)+'\n')
