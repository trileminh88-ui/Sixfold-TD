import math
from PIL import Image,ImageDraw,ImageFont
from lv4 import tiers,pips,K
CW,CH=88,96
RED=(214,40,34);YEL=(255,205,50);GRN=(40,150,80);WHT=(244,238,220);BLU=(40,100,190);GD=(255,214,70);GDd=(190,130,20)
def wave(f,k,s): return round(math.sin(2*math.pi*f/12 - k*.55 + s)*1.4*min(1,k/10))
def pole(d,x,y0,y1):
    d.line((x,y0,x,y1),fill=K,width=4); d.line((x,y0,x,y1),fill=(150,90,40),width=2)
    d.ellipse((x-4,y0-2,x+4,y0+3),fill=(120,112,140),outline=K)  # da chan cot
    d.ellipse((x-3,y1-5,x+3,y1+1),fill=GD,outline=K)
def phuon(d,cx,gy,f):
    for s in (-1,1):
        x=cx+s*29; top=gy-68; pole(d,x,gy-4,top)
        # can cong dau rong + phuong
        d.line([(x,top),(x+s*4,top-3),(x+s*10,top-1),(x+s*11,top+3)],fill=K,width=4)
        d.line([(x,top),(x+s*4,top-3),(x+s*10,top-1),(x+s*11,top+3)],fill=GD,width=2)
        a,b=sorted((x+s*4,x+s*12))
        bands=[RED,YEL,GRN,WHT,BLU]
        for k in range(34):
            o=wave(f,k,s); y=top+4+k; c=bands[min(4,k//7)]
            d.point((a-1+o,y),fill=K); d.point((b+1+o,y),fill=K)
            d.line((a+o,y,b+o,y),fill=c); d.point((a+o,y),fill=GD if k%2==0 else RED); d.point((b+o,y),fill=GD if k%2==0 else RED)
        d.line((a-1,top+3,b+1,top+3),fill=K)
        o=wave(f,34,s); y=top+38; m=(a+b)//2
        for px in (a+1,m,b-1):  # tua
            d.line((px+o,y,px+o,y+6),fill=K,width=3); d.line((px+o,y,px+o,y+4),fill=RED); d.point((px+o,y+5),fill=GD)
def cohoi(d,cx,gy,f):
    for s in (-1,1):
        x=cx+s*28; top=gy-58; pole(d,x,gy-4,top)
        for i in range(15):
            o=wave(f,i+4,s); px=x+s*(i+1)
            for j in range(15):
                e=min(i,j,14-i,14-j); c=[GRN,GRN,WHT,YEL,YEL,RED,RED,RED][e]
                d.point((px,top+3+j+o),fill=c)
            d.point((px,top+2+o),fill=K); d.point((px,top+18+o),fill=K)
            if i%3==1: d.polygon([(px-1,top+19+o),(px+1,top+19+o),(px,top+22+o)],fill=RED,outline=None)
        for j in range(1,15,3):  # tua canh ngoai
            o=wave(f,19,s); px=x+s*16
            d.line((px,top+3+j+o,px+s*2,top+4+j+o),fill=RED); d.point((px,top+3+j+o),fill=YEL)
def tower(i,lv,f,style='phuon'):
    s=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(s); cx=CW//2; gy=CH-6
    d.ellipse((cx-24,gy-7,cx+24,gy+3),fill=(44,78,38,255))
    tiers(d,cx,gy-8,lv); lift=4*min(lv-1,2)
    if lv==4: {'phuon':phuon,'cohoi':cohoi}[style](d,cx,gy,f)
    s.alpha_composite(Image.open(f'../v14/tw/T{i}.png').convert('RGBA'),(cx-24,gy-55-lift))
    pips(ImageDraw.Draw(s),cx,gy-1,lv)
    return s
