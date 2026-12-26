"""Finite exact controls on the Cabannes-Haraux parabolic motion.

Physical length is one and time is shifted to put the last stop at zero.
The wave profile extends by continuing the earlier parabolic blocks backwards.
All s,p inputs and A values are integers in units 1/N.
"""
from functools import cache


@cache
def wave(s, p, N):
    # Physical time, space and block age below are in units 1/(2N).
    d = 2*N
    t = s+p
    x = (s-p) % (2*d)
    orientation = 1 if x <= d else -1
    x = min(x, 2*d-x)
    i = min(0, t // d)
    age = t - i*d
    j = -i
    left = max(0, age-x)
    right = max(0, age-d+x)
    # d*u_x and d*v, temporarily doubled to stay integral.
    ux = (2*j+1)*(d-2*x) + 4*j*(right-left)
    v = 4*j*(-age+left+right)
    value = ux + orientation*v
    assert value % 2 == 0
    return (-1 if i%2 else 1) * (value//2)


def envelope(s, p, N, sign=1, cost=1):
    return max(sign*wave(y,p,N)-cost*abs(s-y)
               for y in range(s-4*N, s+4*N+1))


def formula(s, p, N, sign):
    g = N-min((s-p)%(4*N), (p-s)%(4*N))
    return max(sign*g, N-s-p)


def test(N):
    total = active = slope = locked = 0
    for sign in (1,-1):
        for s in range(-2*N, 2*N+1):
            for p in range(-5*N, 5*N+1):
                w = sign*wave(s,p,N)
                wt = sign*wave(p,s,N)
                assert w == sign*wave(s+2*N,p-2*N,N)
                u = envelope(s,p,N,sign)
                assert u == formula(s,p,N,sign)
                assert u >= w
                assert u == envelope(p,s,N,sign)
                gap = u-w
                up = formula(s,p+1,N,sign)
                wp = sign*wave(s,p+1,N)
                assert 0 <= up-wp <= gap
                assert abs(wp-w) <= 1
                if u > wt and up > sign*wave(p+1,s,N):
                    assert up == u-1
                    slope += 1
                if gap == 0:
                    assert up == wp
                    locked += 1
                total += 1
                active += w != wt
    print("N", N, "tests", total, "moving", active, "strict pursuit", slope, "contacts", locked)


def negatives():
    N = 8
    for cost in (0, 2):
        for s in range(-N, N+1):
            for p in range(-N, N+1):
                if envelope(s,p,N,1,cost) != envelope(p,s,N,1,cost):
                    print("wrong penalty rejected", cost, "at indices", s,p)
                    break
            else:
                continue
            break
        else:
            raise AssertionError("altered cost escaped")
    assert wave(2, -6, N) != wave(-6, 2, N)
    print("symmetry for the original wave rejected at indices 2 -6")


if __name__ == '__main__':
    for denom in (3, 8, 17):
        test(denom)
    negatives()
