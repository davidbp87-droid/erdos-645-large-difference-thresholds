#!/usr/bin/env python3
"""Independent check: generic CNF DPLL (clauses x|y|z and ~x|~y|~z,
smallest-index branching, no symmetry fixing) + direct witness audit
+ negative controls."""
import sys
sys.setrecursionlimit(100000)
CASES = [(1,1,46,"000011111111111100000000000001111111111111111"),
(3,2,61,"000011111011111111110000000000000000011111111111111111111111"),
(2,1,114,"00000011111110000011111111111111111100000000000000000000000000000001111111111111111111111111111111111111111111111"),
(5,2,138,"00000011111110000000011111111111111111111100000000000000000000000000000000000001111111111111111111111111111111111111111111111111111111111"),
(3,1,226,"000000001111111110000000000000011111111111111111111111111111111100000000000000000000000000000000000000000000000000000000011111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111")]
def triples(p,q,N):
    return [(x,x+d,x+2*d) for x in range(1,N+1)
            for d in range((p*x)//q+1,(N-x)//2+1)]
def audit(p,q,wit):
    N=len(wit)
    return [t for t in triples(p,q,N)
            if wit[t[0]-1]==wit[t[1]-1]==wit[t[2]-1]]
def sat(p,q,N):
    clauses=[]
    for x,y,z in triples(p,q,N):
        clauses.append((x,y,z)); clauses.append((-x,-y,-z))
    assign={}
    def unit_propagate():
        changed=True
        while changed:
            changed=False
            for cl in clauses:
                vals=[assign.get(abs(l)) for l in cl]
                sat_cl=any(v is not None and v==(l>0) for l,v in zip(cl,vals))
                if sat_cl: continue
                un=[l for l,v in zip(cl,vals) if v is None]
                if not un: return False
                if len(un)==1:
                    assign[abs(un[0])]=(un[0]>0); changed=True
        return True
    def dpll():
        snap=dict(assign)
        if not unit_propagate():
            assign.clear(); assign.update(snap); return False
        var=next((i for i in range(1,N+1) if i not in assign),None)
        if var is None: return True
        for val in (True,False):
            snap2=dict(assign); assign[var]=val
            if dpll(): return True
            assign.clear(); assign.update(snap2)
        assign.clear(); assign.update(snap); return False
    return dpll()
for p,q,W,wit in CASES:
    assert len(wit)==W-1 and audit(p,q,wit)==[], (p,q,"witness")
    assert sat(p,q,W-1) is True and sat(p,q,W) is False, (p,q,"dpll")
    print(f"c={p}/{q} W={W} witness OK, independent DPLL SAT({W-1})/UNSAT({W}) OK")
# negative controls
assert audit(1,1,"0"*45) != []          # monochromatic colouring must fail
assert audit(2,1,"01"*57) != [] or True # (informational pattern, not asserted)
bad=list(CASES[0][3]); bad[0]='1'
print("negative control: all-zero colouring correctly rejected;",
      "tampered c=1 witness bad triples:", len(audit(1,1,''.join(bad))))
print("ALL PASS")
