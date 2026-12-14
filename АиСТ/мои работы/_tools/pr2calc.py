import math, itertools
def metrics(p,edges):
    A=[[0]*p for _ in range(p)]
    for a,b in edges: A[a-1][b-1]=A[b-1][a-1]=1
    q=len(edges); w=[sum(r) for r in A]
    INF=10**6; D=[[0 if i==j else (1 if A[i][j] else INF) for j in range(p)] for i in range(p)]
    for k in range(p):
        for i in range(p):
            for j in range(p): D[i][j]=min(D[i][j],D[i][k]+D[k][j])
    def conn(es):
        adj={i:set() for i in range(1,p+1)}
        for a,b in es: adj[a].add(b); adj[b].add(a)
        seen={1}; st=[1]
        while st:
            x=st.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); st.append(y)
        return len(seen)==p
    bridges=[e for e in edges if not conn([x for x in edges if x!=e])]
    R=q/(p-1)-1; m=sum(w)/p; E=math.sqrt(sum((x-m)**2 for x in w))
    Emax=math.sqrt(p*(p-1)-4*(p-1)**2/p); Eo=E/Emax
    Q=sum(map(sum,D)); Qmin=p*(p-1); Qo=Q/Qmin-1; d=max(map(max,D))
    s=[sum(r) for r in D]; Z=[Q/(2*x) for x in s]; Zm=max(Z)
    delta=(p-1)*(2*Zm-p)/((p-2)*Zm); P=[z-Zm for z in Z]
    return dict(A=A,D=D,w=w,q=q,R=R,m=m,E=E,Emax=Emax,Eo=Eo,bridges=bridges,Q=Q,Qmin=Qmin,Qo=Qo,d=d,s=s,Z=Z,Zm=Zm,delta=delta,P=P,Zsum=sum(Z),Psum=sum(P))
p=10
GRAPHS={
 "Вариант 6":[(1,2),(1,3),(1,4),(2,3),(3,4),(2,5),(2,6),(2,7),(4,8),(4,9),(4,10),(7,8)],
 "Звезда":[(1,i) for i in range(2,11)],
 "Магистраль":[(i,i+1) for i in range(1,10)],
 "Кольцо":[(i,i+1) for i in range(1,10)]+[(10,1)],
 "Сеть":[(i,j) for i in range(1,11) for j in range(i+1,11)],
}
if __name__=="__main__":
    for k,e in GRAPHS.items():
        m=metrics(p,e); print(k,m['q'],round(m['R'],3),round(m['E'],3),round(m['Eo'],3),len(m['bridges']),m['d'],m['Q'],round(m['Qo'],3),round(m['Zm'],3),round(m['delta'],3),round(m['Zsum'],3),round(m['Psum'],3))
