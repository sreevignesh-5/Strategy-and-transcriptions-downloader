# chit.py: illustrative chit-fund maths for reel idea tam-04 ("Chit fund: who actually wins").
# Model (our own example, not real chit data): Rs 1 lakh chit, 20 members, Rs 5,000 a month,
# 5% foreman commission, auction discount falling in a straight line from 30% (month 1) to 5% (last month).
# Run from the repo root: python -I channels/nukeit/research/analysis_scripts/chit.py   (needs numpy)
# Valid output lines:
#   "winner month 1"  -> about 32.1% a year: the early bidder is really taking an expensive loan.
#   "winner month 20" -> about 11.4% a year: the last member is really saving.
# WARNING: the "winner month 10" line is INVALID. For that cash flow the bisection below never finds a
# sign change, so it stops at its upper limit (hi=1.0) and prints "monthly irr 100.0 annual 409500.0".
# Ignore that line. Do not quote any month-10 figure.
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
