"""Compute directed counts, check the plotted motifs and render the public guide."""
import argparse
from fractions import Fraction as F
import json
from itertools import product
from math import cos, sin, pi
from pathlib import Path
ROOT=Path(__file__).resolve().parent
DIRECTIONS=[(a,b) for a,b in product([-1,0,1],repeat=2) if a or b]
BINARY=["AABA","BBAB","ABBB","ABBB"]
QUEENS=["".join("A" if j==2*i%5 else "B" for j in range(5)) for i in range(5)]
FOREIGN=QUEENS.copy()
FOREIGN[4]=FOREIGN[4][:4]+"X"

def statistics(rows):
    h,w=len(rows),len(rows[0]); n=w*h
    counts={a:sum(s.count(a) for s in rows) for a in "ABX"}
    count=sum(all(rows[(i+d*k)%h][(j+e*k)%w]==letter for k,letter in enumerate("ABBB"))
              for i,j in product(range(h),range(w)) for d,e in DIRECTIONS)
    density=F(count,n); deficit=1-F(5,8)*density
    tv=(abs(F(counts['A'],n)-F(1,5))+abs(F(counts['B'],n)-F(4,5))+F(counts['X'],n))/2
    return dict(words=count,area=n,density=str(density),tv=str(tv),delta=str(deficit),foreign=counts['X'])

def scenes():
    s=[
      ("The sharp binary example",BINARY,2,["Six A cells in sixteen positions.","The highlighted row reads ABBB."],"Ferudun’s binary motif"),
      ("A grid at maximum density",QUEENS,0,["Each A starts eight directed words.","Both the deficit and TV vanish."],"Halberstam–Schildkraut five-queens pattern"),
      ("Change one B to a third letter",FOREIGN,0,["A foreign letter can destroy words.","The highlighted occurrence survives."],"One-cell edit of the five-queens pattern")
    ]
    out=[]
    for name,rows,row,notes,credit in s:
        assert rows[row][:4]=="ABBB"
        stat=statistics(rows)
        assert F(stat['tv'])<=F(14,5)*F(stat['delta'])
        out.append(dict(title=name,rows=rows,ray=row,notes=notes,credit=credit,**stat))
    assert (out[0]['words'],out[0]['delta'],out[0]['tv'])==(24,'1/16','7/40')
    assert F(out[0]['tv'])/F(out[0]['delta'])==F(14,5)
    assert (out[1]['words'],out[1]['delta'],out[1]['tv'])==(40,'0','0')
    assert out[2]['foreign']==1 and F(out[2]['tv'])==F(1,25)
    return out

def draw(scene,phase,step,font_path):
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new("RGB",(960,530),"#faf7ed");d=ImageDraw.Draw(im)
    ink="#233e43"
    def txt(x,y,s,k,col=ink):
        d.text((x,y),s,font=ImageFont.truetype(font_path,k),fill=col)
    txt(35,16,"Reading ABBB on a toroidal word grid",34)
    txt(37,68,scene['title'],23,"#147267")
    n=len(scene["rows"]); angle=.58+.21*sin(phase); scale=295/(n**.93)
    def xy(x,y,z):
        x-=n/2;y-=n/2
        return (236+scale*(x*cos(angle)-y*sin(angle)),255+scale*.53*(x*sin(angle)+y*cos(angle))-z)
    face={"A":("#288177","#17594e","#1e6b60",28),"B":("#e0e6d4","#b4c2ae","#c1ceb9",9),"X":("#ca6d47","#93462e","#ad593a",37)}
    todo=sorted(product(range(n),repeat=2),key=lambda p:p[1]*sin(angle)+p[0]*cos(angle))
    markers=[]
    for i,j in todo:
        a=scene["rows"][i][j];top,left,right,h=face[a]
        shape=[(j+.04,i+.04),(j+.96,i+.04),(j+.96,i+.96),(j+.04,i+.96)]
        floor=[xy(x,y,0) for x,y in shape]; roof=[xy(x,y,h) for x,y in shape]
        for k,col in [(1,left),(2,right)]:d.polygon([roof[k],roof[(k+1)%4],floor[(k+1)%4],floor[k]],fill=col)
        d.polygon(roof,fill=top)
        X,Y=xy(j+.5,i+.5,h)
        if i==scene["ray"] and j<4:
            d.line(roof+[roof[0]],fill="#ad812d",width=3)
        d.text((X,Y),a,fill="#1c403e" if a=="B" else "white",anchor="mm",font=ImageFont.truetype(font_path,16))
    d.line([(456,111),(456,381)],fill="#ccd4c4",width=2)
    txt(478,124,f"{scene['words']} directed words / {scene['area']} cells",23)
    txt(478,184,"Relative deficit",18);txt(730,181,scene["delta"],23,"#147267")
    txt(478,224,"Letter-distribution TV",18);txt(730,221,scene["tv"],23,"#147267")
    for j,s in enumerate(scene["notes"]):txt(478,286+32*j,s,19)
    txt(34,398,scene["credit"],19,"#44605e")
    d.line([(35,431),(924,431)],fill="#c8d4c7",width=2)
    cap=["The ratio (7/40) / (1/16) equals 14/5 exactly.",
         "At density 8/5 the reference histogram is A: 1/5, B: 4/5.",
         "Mixing the first two motifs in wide strips and editing one cell approaches 14/5."][step]
    txt(35,453,cap,20)
    return im
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--font',required=True);args=ap.parse_args()
    s=scenes()
    frames=[draw(s[i//24],i*2*pi/72,i//24,args.font) for i in range(72)]
    frames[0].save(ROOT/"guide.gif",save_all=True,append_images=frames[1:],duration=155,loop=0,optimize=True)
    (ROOT/"explore.html").write_text((ROOT/"viewer-template.html").read_text().replace("/*SCENES*/null",json.dumps(s,ensure_ascii=False)))
if __name__=="__main__":main()
