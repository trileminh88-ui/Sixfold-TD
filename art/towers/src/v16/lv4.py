import math
from PIL import Image,ImageDraw,ImageFont
K=(26,14,30,255); CW,CH=72,84
COL={2:((150,90,40),(214,150,70)),3:((200,140,20),(255,214,70))}; COL[4]=COL[3]
def tiers(d,cx,y,lv):
    n=min(lv-1,2)
    for k in range(n):
        top=y-4*(k+1); rx=23-2*k; dk,lt=COL[lv]
        d.ellipse((cx-rx-1,top-1,cx+rx+1,top+12),fill=K)
        d.ellipse((cx-rx,top+3,cx+rx,top+11),fill=dk); d.rectangle((cx-rx,top+4,cx+rx,top+7),fill=dk)
        d.ellipse((cx-rx,top,cx+rx,top+8),fill=lt)
def flags(d,cx,y,f):
    for sx,s in ((-29,-1),(28,1)):
        x=cx+sx; d.line((x,y,x,y-40),fill=K,width=3); d.line((x,y,x,y-40),fill=(255,214,70),width=1)
        w=round(math.sin(2*math.pi*f/12+s)*2)
        d.polygon([(x,y-41),(x+s*7,y-38+w),(x+s*6,y-33+w),(x,y-29)],fill=(225,40,30),outline=K)
def pips(d,cx,y,lv):
    for i in range(lv):
        x=round(cx+(i-(lv-1)/2)*9)
        d.polygon([(x,y-4),(x+4,y),(x,y+4),(x-4,y)],fill=K); d.polygon([(x,y-3),(x+3,y),(x,y+3),(x-3,y)],fill=(255,226,80))
def tower(i,lv,f):
    s=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(s); cx=36; gy=78
    d.ellipse((cx-24,gy-7,cx+24,gy+3),fill=(44,78,38,255))
    tiers(d,cx,gy-8,lv); lift=4*min(lv-1,2)
    if lv==4: flags(d,cx,gy-6,f)
    s.alpha_composite(Image.open(f'../v14/tw/T{i}.png').convert('RGBA'),(cx-24,gy-55-lift))
    pips(ImageDraw.Draw(s),cx,gy-1,lv)
    return s
