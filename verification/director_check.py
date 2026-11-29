"""Independent lift/recoloring check; no packet imports or certificate tables."""
from fractions import Fraction
from itertools import product
from collections import Counter

directions = [s for s in product((-1, 0, 1), repeat=2) if s != (0, 0)]
words = {}
for w in product('ABX', repeat=4):
    # Numerator of the exact word probability after independent recoloring.
    prob = 1
    for ch, want in zip(w, 'ABBB'):
        prob *= (3 if want == 'A' else 2) if ch == 'X' else 5 * int(ch == want)
    words[''.join(w)] = prob

def check(grid):
    h, w = len(grid), len(grid[0])
    n = h*w
    letters = Counter(''.join(grid))
    a, f = letters['A'], letters['X']
    hits = expected = 0
    for x, y in product(range(h), range(w)):
        for dx, dy in directions:
            word = ''.join(grid[(x+i*dx)%h][(y+i*dy)%w] for i in range(4))
            hits += (word == 'ABBB')
            # On the 4-by-4 periodic lift, the four sites of this ray are distinct.
            expected += words[word]
    missed = 8*a-hits
    assert 28*(expected-625*hits) >= 625*(8*f-2*missed)
    assert 7*expected+4*(625*a+375*f) <= 12*625*n
    assert 75*hits+44*f <= 120*n
    tv = Fraction(abs(5*a-n)+abs(5*letters['B']-4*n)+5*f, 10*n)
    deficit = 1-Fraction(5*hits,8*n)
    assert tv <= Fraction(14,5)*deficit
    return hits,tv,deficit

instances=0
for h,w in [(1,1),(1,2),(1,3),(1,4),(2,2),(2,3),(3,2),(3,3)]:
    for letters in product('ABX',repeat=h*w):
        check([''.join(letters[i:i+w]) for i in range(0,len(letters),w)])
        instances+=1
motif=check(['AABA','BBAB','ABBB','ABBB'])
assert motif==(24,Fraction(7,40),Fraction(1,16))
print('Passed',instances,'ternary grids; sharp motif gives',motif[1]/motif[2])
