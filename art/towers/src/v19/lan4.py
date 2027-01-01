import sys,math,random
sys.path.insert(0,'/home/claude/pixel-art/v16')
from PIL import Image,ImageDraw,ImageFont
from fx4 import tiers,pips,pole,particle,shine,FX,K,RED,YEL,GRN,WHT,N
CW,CH=112,112
spr=Image.open('../v18/lan3.png').convert('RGBA')
def flag(d,cx,gy,f):
    x=cx+33; top=gy-76; pole(d,x,gy-3,top); n=18
    for i in range(n):
        o=round(math.sin(2*math.pi*f/12-i*.45)*2*min(1,i/8)); px=x+1+i
        for j in range(n):
            e=min(i,j,n-1-i,n-1-j); c=[GRN,GRN,WHT,WHT,YEL,YEL,RED,RED,RED][e]
            if abs(i-n//2+.5)+abs(j-n//2+.5)<=2: c=YEL
            d.point((px,top+3+j+o),fill=c)
        d.point((px,top+2+o),fill=K); d.point((px,top+3+n+o),fill=K)
        if i%4==1: d.polygon([(px-1,top+4+n+o),(px+2,top+4+n+o),(px,top+8+n+o)],fill=RED,outline=K)
    for j in range(1,n,4):
        o=round(math.sin(2*math.pi*f/12-n*.45)*2); px=x+1+n
        d.polygon([(px,top+2+j+o),(px,top+5+j+o),(px+4,top+4+j+o)],fill=RED,outline=K)
def motes(d,cx,gy,f,front):   # hai he: tia vang (Quang) + da vun (Tho)
    r=random.Random(7)
    for k in range(14):
        ph=(f/N+k/14)%1; side=-1 if k%2 else 1
        x=cx+side*(22+r.random()*14)+math.sin(ph*6.28+k)*3; y=gy-6-ph*60
        if (k%3==0)!=front or ph>.9: continue
        kind,a,b=FX[0 if (k//2)%2==0 else 5]
        particle(d,kind,a,b,round(x),round(y),ph<.55)
def gold(d,cx,y,lv):   # be vang rong hon be da
    for k in range(2):
        top=y-5*(k+1); rx=34-3*k
        d.ellipse((cx-rx-1,top-1,cx+rx+1,top+15),fill=K)
        d.ellipse((cx-rx,top+4,cx+rx,top+14),fill=(200,140,20)); d.rectangle((cx-rx,top+5,cx+rx,top+9),fill=(200,140,20))
        d.ellipse((cx-rx,top,cx+rx,top+10),fill=(255,214,70))
def tower(lv,f):
    s=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(s); cx=46; gy=CH-8
    d.ellipse((cx-30,gy-8,cx+30,gy+4),fill=(44,78,38,255))
    gold(d,cx,gy-8,lv); lift=9
    if lv==4:
        shine(s,f,cx,gy); d=ImageDraw.Draw(s); flag(d,cx,gy,f); motes(d,cx,gy,f,False)
    s.alpha_composite(spr,(cx-32,gy-61-lift))
    d=ImageDraw.Draw(s); pips(d,cx,gy,lv)
    if lv==4: motes(d,cx,gy,f,True)
    return s
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; f1=ImageFont.truetype(F,28)
frames=[]
for f in range(N):
    c=Image.new('RGB',(600,1180),(34,27,20)); d=ImageDraw.Draw(c)
    d.text((300,24),'Kỳ lân · cấp 4',font=f1,fill=(255,211,90),anchor='mm')
    d.rectangle((20,48,580,608),fill=(63,107,52)); a=tower(4,f).resize((560,560),Image.NEAREST); c.paste(a,(20,48),a)
    d.text((300,638),'So với cấp 3 (cỡ vừa)',font=f1,fill=(243,232,210),anchor='mm')
    d.rectangle((20,662,580,996),fill=(63,107,52))
    for m,lv in enumerate((3,4)):
        b=tower(lv,f).resize((336,336),Image.NEAREST); b=b.crop((28,0,308,336)); c.paste(b,(20+m*280,660),b)
    d.text((300,1026),'Cỡ gần thật',font=f1,fill=(243,232,210),anchor='mm')
    d.rectangle((20,1048,580,1170),fill=(63,107,52))
    for m,lv in enumerate((3,4)):
        s=tower(lv,f).resize((96,96),Image.LANCZOS); c.paste(s,(170+m*160,1060),s)
    frames.append(c)
frames[10].save('chk.png')
pal=Image.new('RGB',(600,1180*3))
for k,j in enumerate((0,8,16)): pal.paste(frames[j],(0,1180*k))
pal=pal.quantize(255,dither=Image.Dither.NONE)
q=[x.quantize(palette=pal,dither=Image.Dither.NONE) for x in frames]
q[0].save('ky lan cap 4.gif',save_all=True,append_images=q[1:],duration=90,loop=0,optimize=True)
