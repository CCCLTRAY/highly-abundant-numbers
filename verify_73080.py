"""A reproducible certificate for the highly abundant number 73080.
Python 3.9 or newer, standard library only. Run without -O.
"""
from math import isqrt
from fractions import Fraction

def sigma(m):
    # Direct trial division, independent of the record sieve.
    return sum(d + (m // d if d*d != m else 0)
               for d in range(1, isqrt(m) + 1) if m % d == 0)

def primes(stop):
    return [p for p in range(2, stop)
            if all(p % d for d in range(2, isqrt(p)+1))]

def records(stop):
    s = [0] * (stop + 1)
    for d in range(1, stop+1):
        for i in range(d, stop+1, d):
            s[i] += d
    a = {}
    best = 0
    for k in range(1, stop+1):
        if s[k] > best:
            best = a[k] = s[k]
    return a

def main():
    if not __debug__:
        raise RuntimeError("Assertions are required. Please run without -O.")
    n, m = 73080, 55440
    rc = records(n)
    assert len(rc) == 128
    assert list(rc.items())[-2:] == [(70560,280098),(n,280800)]
    print("Last two records:", list(rc.items())[-2:])
    assert sigma(n) == 280800 and sigma(m) == 232128
    # sigma(n*p) <= (p+1)*sigma(n). For k = floor((np-1)/m),
    # sigma(k*m) >= k*sigma(m) >= (np/m-1)*sigma(m).
    slope = Fraction(n*sigma(m),m)-sigma(n)
    assert slope > 0
    cutoff = Fraction(sigma(n)+sigma(m),slope)
    print("Real threshold for p:",cutoff)
    witnesses = {2:138600,3:218400,5:360360,7:498960,11:786240,
                 13:942480,17:1219680,19:1386000}
    assert primes(1+int(cutoff)) == list(witnesses)
    for p,h in witnesses.items():
        assert h < n*p and sigma(h) >= sigma(n*p)
        print(p,n*p,sigma(n*p),h,sigma(h))
    # Optional minimality check: for every earlier record find at least one
    # prime multiplier making a new record, and for k>1 a prime predecessor.
    a = records(332640)
    ps = primes(100)
    ups = {}
    for k in rc:
        if k < n:
            ups[k] = next(p for p in ps if k*p in a)
        if k > 1:
            assert any(k % p == 0 and k//p in rc for p in ps)
    print("Earlier records:", len(ups), "max product:", max(k*p for k,p in ups.items()))
    print("All checks passed.")

if __name__ == "__main__":
    main()
