"""Exact checks for the ideal a/4 stacking examples."""
from fractions import Fraction as Q
from collections import Counter


def mul(P, R):
    return [[sum(P[i][k]*R[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def transition(r, delta):
    B = r*(1-delta)
    A = B+delta
    return [[A, 1-A], [B, 1-B]]


def counts(word, lag):
    a = [1 if v == 'L' else -1 for v in word]
    return Counter(sum(a[(i+j) % len(a)] for j in range(lag)) for i in range(len(a)))


def mod4_profile(word):
    result = []
    for k in range(len(word)):
        row = [0]*4
        for s, m in counts(word, k).items():
            row[s % 4] += m
        result.append(row)
    return result


def orbit(word):
    comp = word.translate(str.maketrans('LR', 'RL'))
    return {w[k:]+w[:k] for w in (word, word[::-1], comp, comp[::-1]) for k in range(len(w))}


if __name__ == '__main__':
    r, delta = Q(2,5), Q(1,4)
    P, R = transition(r,delta), transition(r,-delta)
    assert P != R and mul(P,P) == mul(R,R)
    u, v = 'RRRRLRLRLLLL', 'RRRLRLLLRRLL'
    assert u not in orbit(v)
    assert mod4_profile(u) == mod4_profile(v)
    d = counts(u,3)
    d.subtract(counts(v,3))
    assert {s:m for s,m in d.items() if m} == {-3:1,-1:-1,1:-1,3:1}
    print('Exact transition, 12 cyclic rows and lag-three difference checks passed.')
