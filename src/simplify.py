from itertools import combinations

def simplify(minterms: list[int], variables: int) -> list[str]:
    if type(variables) is not int or not 1 <= variables <= 4: raise ValueError("variables must be 1..4")
    limit=1<<variables; terms=set(minterms)
    if not terms or any(type(m) is not int or not 0<=m<limit for m in terms): raise ValueError("minterms must be nonempty and in range")
    current={format(m,f"0{variables}b") for m in terms}; primes=set()
    while current:
        used=set(); following=set()
        for left,right in combinations(sorted(current),2):
            diff=[i for i,(a,b) in enumerate(zip(left,right)) if a!=b]
            if len(diff)==1:
                i=diff[0]; following.add(left[:i]+"-"+left[i+1:]); used.update((left,right))
        primes.update(current-used); current=following
    def covers(pattern,m):
        bits=format(m,f"0{variables}b")
        return all(p=="-" or p==b for p,b in zip(pattern,bits))
    candidates=sorted(primes); best=None
    for count in range(1,len(candidates)+1):
        valid=[]
        for group in combinations(candidates,count):
            if all(any(covers(pattern,m) for pattern in group) for m in terms):
                valid.append(group)
        if valid:
            best=min(valid,key=lambda group:(sum(p.count("0")+p.count("1") for p in group),group)); break
    if best is None: raise RuntimeError("cover not found")
    return list(best)

if __name__=="__main__": print(simplify([1,3,5,7],3))
