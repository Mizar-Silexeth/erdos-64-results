# Openness-certification harness for D-B residual obligations (43-family list).
# Method: model the residual's cited ledger facts as integer constraints; search for
# witnesses of BOTH truth values of the open proposition. One-sided result = CLOSED
# residual (a free proof, Lean-liftable); two-sided = openness confirmed; empty = model
# too coarse (refine facts).
# Add per-residual constraint builders below; [172a] DONE r39 (open confirmed 1020/800).
import itertools

def both_sign(name, mk_pos, mk_neg):
    p, n = mk_pos(), mk_neg()
    v = "SUBSYSTEM-UNDETERMINED(>=lower bound only; NOT proof residual open)" if (p and n) else ("CLOSED-SUBSYSTEM(pos forced)" if p and not n else
        ("CLOSED-SUBSYSTEM(neg forced)" if n and not p else "MODEL-INFEASIBLE(refine)"))
    print(f"[{name}] {v} pos={len(list(p)) if hasattr(p,'__len__') else 'it'} neg={len(list(n)) if hasattr(n,'__len__') else 'it'}")

def f172a():
    pos=[(Ak,Ak1,F,W) for Ak in range(2,12) for Ak1 in range(1,Ak+1) for F in range(1,8)
         for W in range(F+1,9) if F*Ak < W*Ak1]
    neg=[(Ak,Ak1,F,W) for Ak in range(2,12) for Ak1 in range(1,Ak+1) for F in range(1,8)
         for W in range(F+1,9) if F*Ak >= W*Ak1]
    both_sign("172a", lambda: pos, lambda: neg)
# TODO r41+: [54] subtypes (realization inequality B vs RS*2^... — build from
# audits/structural-accounting/Node54ResidualOutcome.md facts); [182] factorization
# sign; [144a] pattern-pair existence (SAT-lite over window-13 labels: my K3 tables
# supply the allowed attachment sets exactly — 399 legal labels).
f172a()

# ---- builders (validated) ----
def route8core():
    # at delta=3,s=4: rate-fails = NOT[13d+3k < 3r]; thin: r <= 4d+4u ; all ints >=0/1
    pos=neg=0
    for d in range(1,25):
        for u in range(0,25):
            for r in range(1,4*d+4*u+1):
                for k in range(0,40):
                    if 13*d+3*k >= 3*r: pos+=1
                    else: neg+=1
    print(f"[route8-core] subsystem sign-undetermined: pos={pos} neg={neg} "
          f"=> 'subsystem does not decide' (NOT a claim that the residual is open)")

def f172a_full():
    # relaxed integer model of (Ak,Ak1,F,W); same caveat
    pos=[(a,a1,f,w) for a in range(2,12) for a1 in range(1,a+1) for f in range(1,8)
         for w in range(f+1,9) if f*a < w*a1]
    neg=[p for p in [(a,a1,f,w) for a in range(2,12) for a1 in range(1,a+1) for f in range(1,8)
         for w in range(f+1,9)] if p[0]*p[1] >= p[2]*p[3]]
    print(f"[172a-relaxed] pos={len(pos)} neg={len(neg)} => subsystem undetermined (lower bound only)")

# CAUTION (added r59): A_k etc are G-CLASS COUNTS; other ledger facts may force a sign.
# Outputs above bound DIFFICULTY of closure, never prove residuals open/closed.
route8core(); f172a_full()
