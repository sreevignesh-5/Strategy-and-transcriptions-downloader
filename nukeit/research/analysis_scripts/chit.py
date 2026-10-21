import numpy as np
N=20; chit=100000; inst=chit/N; comm=0.05*chit
# discount schedule: linearly from 30% at month1 to 5% (= commission only) at last month
disc=np.linspace(0.30,0.05,N)
pay=[]; prize=[]
for m in range(N):
    d=disc[m]*chit
    div=(d-comm)/N
    pay.append(inst-div)
    prize.append(chit-d)
def irr(cfs):
    lo,hi=-0.99,1.0
    f=lambda r: sum(c/(1+r)**t for t,c in enumerate(cfs))
    for _ in range(200):
        mid=(lo+hi)/2
        if f(lo)*f(mid)<=0: hi=mid
        else: lo=mid
    return mid
for w in [0,9,N-1]:
    cfs=[-p for p in pay]
    cfs[w]+=prize[w]
    r=irr(cfs)
    print('winner month',w+1,'prize',round(prize[w]),'total paid',round(sum(pay)),'monthly irr',round(r*100,2),'annual',round(((1+r)**12-1)*100,1))
print('foreman total commission',comm*N)
