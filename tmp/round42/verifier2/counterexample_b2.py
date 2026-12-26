import math
def primes_upto(n):
    s=bytearray([1])*(n+1); s[0]=s[1]=0
    for p in range(2,int(n**0.5)+1):
        if s[p]: s[p*p::p]=bytes([0])*len(s[p*p::p])
    return [i for i in range(2,n+1) if s[i]]
for x in (10**6,10**7):
    z=x**0.1
    pr=primes_upto(x)
    cnt=sum(1 for p in pr if p>z and (p+2)%9==0)
    print(x,'count(n prime,9|n+2,n>z)=',cnt,' x^0.9=',round(x**0.9),' x/logx=',round(x/math.log(x)))
