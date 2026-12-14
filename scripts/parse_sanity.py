def parse_tree(proj):
    # cyclic reading: close the word with the start vertex so the last block can complete.
    w = proj + [proj[0]]
    idx={}; nodes=[]; ok=True
    for i,v in enumerate(w):
        if v in idx:
            start=idx[v]
            block=w[start:i]
            if len(block)!=len(set(block)) or len(block)%2==0:
                ok=False; break
            nodes.append(block)
            for j in range(i-1,start-1,-1):
                if w[j] in idx: del idx[w[j]]
        idx[v]=i
    return ok,len(nodes),len(idx)
cases = {
 "simple 4-cycle":      [0,1,2,3],
 "fig8 3v5 word":       [0,1,2,0,3,4,5,6],
 "K4 Q3 walk":          [0,2,3,1,2,0,1,3],
 "C3 twice (the doubt)": [0,2,1,0,2,1],
 "bridge P2":           [0,1,2,0,3,4,5,3],
}
for k,v in cases.items(): print(k, parse_tree(v))
