# Clean-room NECK2 verifier (v2): exhaustive labeled n<=6 + random n 7..9 sampling.
# For every connected G and every simple cycle D of the double cover with len(D)<=12:
# project to W, run the stack first-return parser, assert all blocks are odd simple cycles,
# stack empties on closure, and the sheet/parity invariants of Lemma 1 hold independently.
import sys, random
sys.setrecursionlimit(100000)
def dbl(n,G):
    H=[set() for _ in range(2*n)]
    for u in range(n):
        for v in G[u]:
            H[u].add(v+n); H[u+n].add(v)
    return [sorted(H[u]) for u in range(2*n)]
def cycles_upto(H,N,Lmax):
    out=[]
    for s in range(N):
        stack=[([s],{s})]
        while stack:
            path,vis=stack.pop()
            u=path[-1]
            for w in H[u]:
                if w==path[0] and 4<=len(path)<=Lmax:
                    out.append(tuple(path))
                elif w>s and w not in vis and len(path)<Lmax:
                    stack.append((path+[w],vis|{w}))
    return out
def parse_tree(proj):
    idx={}; nodes=[]; ok=True
    for i,v in enumerate(proj):
        if v in idx:
            start=idx[v]
            block=proj[start:i]
            if len(block)!=len(set(block)) or len(block)%2==0:
                ok=False; break
            nodes.append(block)
            for j in range(i-1,start-1,-1): del idx[proj[j]]
        idx[v]=i
    return ok,len(nodes),len(idx)
def lem1(proj):
    # independent re-check of Lemma 1 invariants (b),(c)
    occ={}
    for i,v in enumerate(proj): occ.setdefault(v,[]).append(i)
    for v,ix in occ.items():
        if len(ix)>2: return False
        if len(ix)==2 and (ix[1]-ix[0])%2==0: return False
    return True
def all_graphs(n):
    P=[(i,j) for i in range(n) for j in range(i+1,n)]
    for m in range(1<<len(P)):
        G=[[] for _ in range(n)]
        for k,(i,j) in enumerate(P):
            if m>>k&1: G[i].append(j); G[j].append(i)
        yield G
def connected(G):
    n=len(G); seen={0}; st=[0]
    while st:
        u=st.pop()
        for v in G[u]:
            if v not in seen: seen.add(v); st.append(v)
    return len(seen)==n
def rand_conn(n, p):
    while True:
        G=[[] for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                if random.random()<p: G[i].append(j); G[j].append(i)
        if connected(G): return G
tot=0;fails=0;ex=[]
def run(G):
    global tot,fails
    n=len(G); H=dbl(n,G)
    for D in cycles_upto(H,2*n,12):
        proj=[x%n for x in D]
        tot+=1
        ok,nn,lo=parse_tree(proj)
        l1=lem1(proj)
        if (not ok) or lo>0 or (not l1):
            fails+=1
            if len(ex)<6: ex.append((n,tuple(D),ok,lo,l1))
for n in range(3,7):
    for G in all_graphs(n):
        if connected(G): run(G)
    print("exhaustive n<=",n,"cycles:",tot,"fails:",fails, flush=True)
random.seed(6464)
for n in (7,8,9):
    for _ in range(150):
        run(rand_conn(n,0.45))
    print("random n=",n,"cumulative cycles:",tot,"fails:",fails, flush=True)
print("FINAL:",tot,"cover cycles;",fails,"NECK2 failures")
for e in ex: print("FAIL:",e)
