import math,random
from PIL import Image,ImageDraw,ImageFont
from lv4 import tiers,pips,K
from flag import pole,wave,RED,YEL,GRN,WHT,GD
CW,CH=96,96; N=24
FX={3:('lua',(255,120,40),(255,220,90)),2:('giot',(80,170,240),(220,245,255)),4:('la',(70,190,80),(180,240,110)),
    5:('da',(160,120,80),(225,195,140)),0:('sao',(255,205,50),(255,250,220)),1:('dom',(160,100,230),(225,195,255))}
def flag(d,cx,gy,f):
    x=cx+27; top=gy-64; pole(d,x,gy-3,top)
    n=18
    for i in range(n):
        o=round(math.sin(2*math.pi*f/12-i*.45)*2*min(1,i/8)); px=x+1+i
        for j in range(n):
            e=min(i,j,n-1-i,n-1-j); c=[GRN,GRN,WHT,WHT,YEL,YEL,RED,RED,RED][e]
            if i==n//2 and j==n//2: c=YEL
            if abs(i-n//2+.5)+abs(j-n//2+.5)<=2: c=YEL
            d.point((px,top+3+j+o),fill=c)
        d.point((px,top+2+o),fill=K); d.point((px,top+3+n+o),fill=K)
        if i%4==1:  # rang cua duoi
            d.polygon([(px-1,top+4+n+o),(px+2,top+4+n+o),(px,top+8+n+o)],fill=RED,outline=K)
    for j in range(1,n,4):
        o=round(math.sin(2*math.pi*f/12-n*.45)*2); px=x+1+n
        d.polygon([(px,top+2+j+o),(px,top+5+j+o),(px+4,top+4+j+o)],fill=RED,outline=K)
def particle(d,kind,a,b,x,y,big):
    q=3 if big else 2
    if kind=='lua': d.polygon([(x,y-q-1),(x+q-1,y),(x,y+2),(x-q+1,y)],fill=a); d.rectangle((x,y-1,x,y),fill=b)
    elif kind=='giot': d.polygon([(x,y-q-1),(x+q,y+1),(x,y+q),(x-q,y+1)],fill=a); d.point((x,y),fill=b)
    elif kind=='la': d.polygon([(x-q-1,y),(x,y-q),(x+q+1,y),(x,y+q)],fill=a,outline=K); d.line((x-q,y,x+q,y),fill=b)
    elif kind=='da': d.polygon([(x-q,y),(x,y-q),(x+q,y),(x+1,y+q)],fill=a,outline=K); d.point((x,y-1),fill=b)
    else:
        d.line((x-q-1,y,x+q+1,y),fill=a); d.line((x,y-q-1,x,y+q+1),fill=a); d.point((x,y),fill=b)
def motes(d,i,cx,gy,f,front):
    kind,a,b=FX[i]; r=random.Random(i+3)
    for k in range(12):
        ph=(f/N+k/12)%1; side=-1 if k%2 else 1
        x=cx+side*(16+r.random()*12)+math.sin(ph*6.28+k)*3
        y=gy-6-ph*52
        if (k%3==0)!=front or ph>.9: continue
        particle(d,kind,a,b,round(x),round(y),ph<.55)
def shine(s,f,cx,gy):
    ph=(f%N)/N*2.2
    if ph>1: return
    px=s.load(); x0=cx-28+ph*56
    for y in range(gy-18,gy+6):
        for x in range(int(x0),int(x0)+3):
            xx=x+(y-gy)//2
            if 0<=xx<s.width and px[xx,y][:3] in ((200,140,20),(255,214,70)): px[xx,y]=(255,250,215,255)
def tower(i,lv,f,fx=True):
    s=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(s); cx=CW//2-6; gy=CH-6
    d.ellipse((cx-24,gy-7,cx+24,gy+3),fill=(44,78,38,255))
    tiers(d,cx,gy-8,lv); lift=4*min(lv-1,2)
    if lv==4:
        shine(s,f,cx,gy); d=ImageDraw.Draw(s); flag(d,cx,gy,f)
        if fx: motes(d,i,cx,gy,f,False)
    s.alpha_composite(Image.open(f'../v14/tw/T{i}.png').convert('RGBA'),(cx-24,gy-55-lift))
    d=ImageDraw.Draw(s); pips(d,cx,gy-1,lv)
    if lv==4 and fx: motes(d,i,cx,gy,f,True)
    return s
