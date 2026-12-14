import sys, random
sys.setrecursionlimit(100000)
# NECK2 verifier v4 (parser fixed: plain odd cycle accepted without leg-strip)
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
def parse(w, depth=0):
    if depth>60: return None
    if len(w)==2: return 0
    v0=w[0]
    ret=None
    for i in range(2,len(w)):
        if w[i]==v0: ret=i; break
    if ret is None: return None
    block=w[:ret+1]
    total=0
    # try plain cycle first
    cyc=block[:-1]
    if len(set(cyc))==len(cyc) and len(cyc)%2==1:
        total+=1
    else:
        # leg-strip: block = v0 c1..ck INNER ck..c1 v0
        k=0; m=len(block)-1
        while k+1 < m-k-1 and block[k+1]==block[m-k-1]: k+=1
        inner=block[k:m-k+1]
        if k==0 or len(inner)<3 or len(inner)>=len(block): return None
        if inner[0]!=inner[-1]: return None
        sub=parse(inner, depth+1)
        if sub is None: return None
        total+=sub
    rest=w[ret:]
    if len(rest)>2:
        sub=parse(rest, depth+1)
        if sub is None: return None
        total+=sub
    return total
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
def rand_conn(n,p):
    while True:
        G=[[] for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                if random.random()<p: G[i].append(j); G[j].append(i)
        if connected(G): return G
tot=fails=0; ex=[]
def run(G):
    global tot,fails
    n=len(G); H=dbl(n,G)
    for D in cycles_upto(H,2*n,14):
        proj=[x%n for x in D]+[D[0]%n]
        tot+=1
        if parse(proj) is None:
            fails+=1
            if len(ex)<8: ex.append((n,D))
for n in range(3,7):
    for G in all_graphs(n):
        if connected(G): run(G)
    print("n<=",n,"cycles:",tot,"fails:",fails, flush=True)
random.seed(64)
for n in (7,8,9,10):
    for _ in range(120): run(rand_conn(n,0.4))
    print("rand n=",n,"cum:",tot,"fails:",fails, flush=True)
print("FINAL",tot,"cycles;",fails,"unparsable")
for e in ex: print("EX",e)
