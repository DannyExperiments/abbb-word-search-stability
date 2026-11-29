"""Independent integer transform, planar-ray counts and short-torus multiplicities."""
import json
from itertools import product
from collections import Counter
from pathlib import Path
import sys

base = Path(sys.argv[1])
cert = json.loads((base/'certificate.json').read_text())
D = cert['den']
assert D == 256 and cert['mode'] == 'foreign'
dirs = [d for d in product((-1, 0, 1), repeat=2) if d != (0, 0)]
xy = list(product(range(4),repeat=2))

def flatten(pos): return sum(1 << (4*r+c) for r,c in pos)
def shape(mask): return [p for i,p in enumerate(xy) if mask >> i & 1]
def transforms(points):
    for swap in (False,True):
        for rsign,csign in product((1,-1),repeat=2):
            ans = []
            for i,j in points:
                r,c = (j,i) if swap else (i,j)
                ans.append((r if rsign==1 else 3-r,c if csign==1 else 3-c))
            yield ans
def canonical(points):
    def translated(S):
        row=min(r for r,c in S);col=min(c for r,c in S)
        return tuple(sorted((r-row,c-col) for r,c in S))
    return min(translated(s) for s in transforms(points))

# Coefficients of monomials indexed by masks. The subset zeta transform
# performs all evaluations E_M(W)=1 iff M subset W simultaneously.
phi = [0]*(1<<16)
for m,n,k in cert['terms']:
    assert all(0<x<1<<16 for x in (m,n))
    assert canonical(shape(m)) == canonical(shape(n))
    for points in transforms(shape(m)): phi[flatten(points)] += k
    for points in transforms(shape(n)): phi[flatten(points)] -= k
for b in range(16):
    u=1<<b
    for lo in range(0,len(phi),2*u):
        for j in range(u): phi[lo+u+j]+=phi[lo+j]
assert sum(phi)==0

# Generate all allowable bounded arrows from their endpoints and the 8 directions.
rays=[]
for r,c in xy:
    for dr,dc in dirs:
        if (r+3*dr,c+3*dc) in xy:
            idx = tuple(4*(r+j*dr)+c+j*dc for j in range(4))
            rays.append((idx,1 if (dr==0 or dc==0) else 4))
assert len(rays)==20 and sum(w for _,w in rays)==32
corners = {0,3,12,15}
maskrays=[(sum(1<<i for i in idx),1<<idx[0],w) for idx,w in rays]
cornerbits=sum(1<<i for i in corners)
def score(W):
    starts=0;O=0
    for mask,s,weight in maskrays:
        if (W & mask)==s: O+=weight; starts |=s
    return O,bin(W & cornerbits & ~starts).count('1')
G={}
for ln in (base/'ferudun-density.txt').read_text().splitlines():
    if ln.startswith('#') or not ln:continue
    i,v=ln.split()
    if i=='q':assert int(v)==280
    else:
        assert int(i) not in G and 0<=int(i)<4096
        G[int(i)]=int(v)
def delta(w):return G.get(w & 4095,0)-G.get(w >> 4,0)
histA=Counter();histB=Counter()
for W in range(1<<16):
    O,J=score(W); wt=sum(1<< (4*j+i) for i,j in shape(W))
    histA[224*D-(D*(35*O+20*J)+phi[W])]+=1
    histB[480-(70*O+10*len(shape(W))+delta(W)+delta(wt))]+=1
assert min(histA)==min(histB)==0
print(f'{len(cert["terms"])} translated-congruent pairs, 65536 windows each; equality counts {histA[0]} (foreign), {histB[0]} (binary).')

def torus(n,m,seq):
    def letter(x,y):return seq[(x%n)*m+(y%m)]
    direct=0;weighted=0; foreign_corners=0
    for x,y in product(range(n),range(m)):
        for dx,dy in dirs:
            if ''.join(letter(x+j*dx,y+j*dy) for j in range(4))=='ABBB':
                direct+=1
        window=[letter(x+i,y+j) for i,j in xy]
        for idx,w in rays:
            if ''.join(window[i] for i in idx)=='ABBB': weighted+=w
        foreign_corners+=sum(window[j]=='C' for j in corners)
        bits=sum(1<<i for i,v in enumerate(window) if v!='B')
        O,J=score(bits)
        original=sum(w for idx,w in rays if ''.join(window[i] for i in idx)=='ABBB')
        assert 7*original+4*sum(window[j]=='C' for j in corners)<=7*O+4*J
    assert 4*direct==weighted and foreign_corners==4*seq.count('C')
    assert 35*direct+20*seq.count('C')<=56*n*m
    return direct
small=0
for n,m in [(1,1),(1,2),(2,1),(1,3),(3,1),(1,4),(4,1),(2,2),(2,3),(3,2),(1,5),(5,1)]:
    for s in product('ABC',repeat=n*m):
        torus(n,m,s);small+=1
print(f'All {small} ternary arrays on 12 small rectangular tori obey both multiplicity identities and the corner comparison.')
for n, board, expected in [(4,'AABABBABABBBABBB',24),(5,''.join('A' if j==2*i%5 else 'B' for i,j in product(range(5),repeat=2)),40)]:
    assert torus(n,n,board)==expected
print('4-by-4 and 5-by-5 witnesses: 24 and 40 directed occurrences.')
