"""Exact signed-direction check over three letters, without a side-length shortcut."""
from fractions import Fraction
from itertools import product

dirs = [(x,y) for x,y in product((-1,0,1),repeat=2) if x or y]
def count(grid,r,s):
    def at(i,j):return grid[i%r*s+j%s]
    return sum(at(i,j)=='A' and all(at(i+k*dx,j+k*dy)=='B' for k in (1,2,3))
               for i,j in product(range(r),range(s)) for dx,dy in dirs)
def test():
    grids=0
    for r,s in ((1,1),(1,2),(1,3),(1,4),(1,5),(2,2),(2,3),(2,4)):
        for chars in product('ABX', repeat=r*s):
            n=r*s; K=count(chars,r,s); A=chars.count('A'); B=chars.count('B'); X=n-A-B
            # 40*TV numerator in probability units, using the half-absolute-sum definition.
            # 1/(10*n) normalizes the absolute-sum numerator.
            tv10=abs(5*A-n)+abs(5*B-4*n)+5*X
            assert tv10==max(2*(n-5*A),2*(4*n-5*B),10*X)
            assert 4*tv10 <=14*(8*n-5*K)
            assert 44*X<=15*(8*n-5*K)
            grids+=1
    for rows in [('AABA','BBAB','ABBB','ABBB'),tuple(''.join('A' if j==(2*i)%5 else 'B' for j in range(5)) for i in range(5))]:
        grid=''.join(rows); n=len(grid); K=count(grid,len(rows),len(rows[0]))
        print(f'{len(rows)}x{len(rows[0])}: {grid.count("A")} A, {K} occurrences, c={Fraction(K,n)}')
    print(f'{grids} tiny rectangular three-letter grids checked, counting indexed directions separately.')
if __name__=='__main__':
    test()
