import itertools, sys
sys.setrecursionlimit(100000)
# RIGID lemma probe: connected graphs on s vertices where exactly two vertices x,y have
# degree 2 (terminals of a 2-edge-cut side), all others degree 3. Compute L = set of
# x-y path lengths. Report |L| == 1 ("rigid side") and whether the side has cycles.
def gen(s):
    # brute force all graphs on s labelled vertices with degree seq: two 2s, rest 3s
    # edges: (3*(s-2)+4)//2 = (3s-2)/2 must be integer: s even!
    if (3*(s-2)+4) % 2: return
    m = (3*(s-2)+4)//2
    pairs = [(i,j) for i in range(s) for j in range(i+1,s)]
    for es in itertools.combinations(pairs, m):
        deg=[0]*s
        for a,b in es: deg[a]+=1; deg[b]+=1
        twos=[i for i in range(s) if deg[i]==2]
        if len(twos)!=2 or any(d not in (2,3) for d in deg): continue
        G=[[] for _ in range(s)]
        for a,b in es: G[a].append(b); G[b].append(a)
        # connected?
        x,y=twos
        seen={x}; st=[x]
        while st:
            u=st.pop()
            for v in G[u]:
                if v not in seen: seen.add(v); st.append(v)
        if len(seen)<s: continue
        yield G,x,y
def pathlens(G,x,y):
    lens=set()
    def dfs(u,seen,d):
        if u==y:
            lens.add(d); return
        for w in G[u]:
            if w not in seen: dfs(w,seen|{w},d+1)
    dfs(x,{x},0)
    return lens
def has_cycle(G):
    # cyclomatic >= 1: any vertex degree sum: edges vs vertices
    E=sum(len(g) for g in G)//2
    return E >= len(G)
for s in [4,6,8]:
    rigid=0; total=0; ex=[]
    for G,x,y in gen(s):
        total+=1
        L=pathlens(G,x,y)
        if len(L)==1:
            rigid+=1
            if len(ex)<4: ex.append((L, has_cycle(G), [sorted(G[i]) for i in range(s)]))
    print(f"s={s}: sides={total}, rigid(|L|=1)={rigid}")
    for e in ex[:3]: print("  rigid example:", e)
