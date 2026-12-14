# P64 counterexample hunt v3 (corrected gluing): sides have terminals of internal degree
# 1, 2 or 3 (glue-edge adds 1); exactly 4 cut-edge ends total; rest of vertices degree 3.
# 4-cut: 4 single-end edges (mult 1); 2-cut: 2 double-end terminals. FULL simple cycle
# scan for powers {4,8,16,32}; require cubic (all deg 3), connected, 2-connected; n >= 41.
import itertools, sys
sys.setrecursionlimit(100000)
def gen_sides(s, mult):   # mult: list of cut-edge multiplicities per terminal (sum k)
    P=[(i,j) for i in range(s) for j in range(i+1,s)]
    req={i:3-m for i,m in enumerate(mult)}
    m_edges=(3*s-sum(mult))//2
    for es in itertools.combinations(P, m_edges):
        deg=[0]*s
        for a,b in es: deg[a]+=1; deg[b]+=1
        if any(deg[i]!=req[i] for i in req): continue
        if any(d not in (1,2,3) for d in deg): continue
        G=[[] for _ in range(s)]
        for a,b in es: G[a].append(b); G[b].append(a)
        seen={0}; st=[0]
        while st:
            u=st.pop()
            for v in G[u]:
                if v not in seen: seen.add(v); st.append(v)
        if len(seen)<s: continue
        if sum(len(x) for x in G)//2 - s + 1 < 1: continue
        yield G
def connected(G):
    n=len(G); seen={0}; st=[0]
    while st:
        u=st.pop()
        for v in G[u]:
            if v not in seen: seen.add(v); st.append(v)
    return len(seen)==n
def is2conn(G):
    n=len(G)
    for a in range(n):
        seen=set(); st=[]
        for s in range(n):
            if s!=a: seen={s}; st=[s]; break
        while st:
            u=st.pop()
            for v in G[u]:
                if v!=a and v not in seen: seen.add(v); st.append(v)
        if len(seen)!=n-1: return False
    return True
def has_power(G,POW={4,8,16,32}):
    n=len(G)
    for s0 in range(n):
        stk=[([s0],{s0})]
        while stk:
            p,v=stk.pop(); u=p[-1]
            for w in G[u]:
                if w==p[0]:
                    if len(p) in POW: return True
                elif w>s0 and w not in v and len(p)<32:
                    stk.append((p+[w],v|{w}))
    return False
def glue(A,tA,B,tB,pi):
    sA=len(A); G=[list(x) for x in A]+[list(x) for x in B]
    for k in range(4):
        u=tA[pi[k]][0]; v=sA+tB[k][0]
        G[u].append(v); G[v].append(u)
    return [sorted(x) for x in G]
# sA=6 with (3,3,2,2): terminals 0,1 mult1 and 2,3 mult1 (4 cut edges, each at its own term)
sides=[]
for s in (6,8):
    mult=[1,1,1,1]+[0]*(s-4)
    cnt=0
    for G in gen_sides(s,mult): cnt+=1
    print("sides",s,":",cnt)
    sides.append(cnt)
