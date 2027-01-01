import os,math
os.chdir('../v17'); exec(open('fix.py').read().split("for n,f in dict(")[0]); os.chdir('../v18')
from PIL import Image,ImageDraw,ImageFont
WH=['#5a6490','#8a98c0','#bcc8e4','#e8eefc','#ffffff']
TN=['#5a2c14','#8c4c22','#bc7434','#e0a052','#fcd28c']
FOX=['#6a5070','#9c84a0','#cebcd0','#f2e8f2','#ffffff']
def ped2(a,c1,c2,r):   # vien be hai mau = hai he
    a.part([ell(32,58,r,5.4)],ST[:4],bias=-.1); a.part([ell(32,55.5,r,5.4)],ST[1:])
    for x in range(32-r+3,32+r-2):
        y=round(55.5+5.4*math.sqrt(max(0,1-((x+.5-32)/r)**2)))+1; a.px(x,y,c1 if x<32 else c2)
def tail(a,p,r,tip,base=FOX):
    a.part(bez(p,2.2,r),base[1:],bias=.15); x,y=p[3]; a.part([ell(x,y,r*.85,r*.85)],tip[1:],bias=.15)
# ---- HO LY (Quang + Am)
def fox(k):
    a=Art(); ped2(a,GD[3],PU[3],[17,20,24][k])
    if k==0: tail(a,[(38,50),(52,52),(55,42),(50,36)],5,PU)
    if k==1:
        for p in ([(38,48),(50,40),(46,26),(52,18)],[(40,49),(54,48),(58,36),(57,29)],[(38,51),(50,56),(60,50),(60,42)]): tail(a,p,5,PU)
    if k==2:
        for i in range(9):
            t=math.pi*(1.0+i/8.0); x=32+27*math.cos(t); y=30+26*math.sin(t)
            tail(a,[(32,46),(32+12*math.cos(t),40+12*math.sin(t)),(32+24*math.cos(t),30+20*math.sin(t)),(x,y)],4.6,PU if i%2==0 else GD)
    s=[.82,.95,1.0][k]; cy=[40,34,33][k]
    a.part([ell(32,48,9*s,8*s)],FOX[1:],bias=.1); a.part([ell(32,48,5*s,6*s)],CR[1:],rim=False,bias=.2)
    for x in (27,37): a.part([cap(x,49,x,54,2.6,2.8)],FOX[1:],bias=.15); a.part([ell(x,54,2.8,1.8)],PU[2:])
    for d in (-1,1):
        a.part([cap(32+d*8*s,cy-5,32+d*14*s,cy-18*s,4.6*s,.8)],FOX[1:],bias=.15); a.part([cap(32+d*9*s,cy-7,32+d*13*s,cy-15*s,2*s,.5)],PU[2:])
    a.part([ell(32,cy,13*s,11*s),cap(21,cy+3,43,cy+3,3.4*s)],FOX[1:],bias=.18); a.part([ell(32,cy+6*s,6*s,4*s)],CR[2:],rim=False,bias=.2)
    eyes(a,26,38,cy,[3,4,4][k]); a.part([ell(32,cy+5,1.8,1.3)],PU[1:]); a.line((30,cy+8),(34,cy+8),OUT); cheek(a,20,cy+5); cheek(a,43,cy+5)
    if k: a.part([ell(32,cy-8,2.2,2.6)],GD[2:],bias=.2)
    if k==2: a.part(bez([(24,46),(28,50),(36,50),(40,46)],1.6,1.6),GD[1:]); a.part([ell(32,50,2.4,2.4)],PU[3:]); spark(a,[(5,50),(59,50),(32,4)])
    return a
# ---- HAC TUYET (Quang + Thuy)
def crystal(a,x,y,r):
    a.poly([(x,y-r),(x+r*.6,y),(x,y+r),(x-r*.6,y)],BL[3]); a.poly([(x,y-r),(x,y+r),(x-r*.6,y)],BL[4])
def hac(k):
    a=Art(); ped2(a,GD[3],BL[3],[17,20,24][k])
    if k==0:
        for x in (27,37): a.part([cap(x,48,x,54,1.4)],GD[:4]); a.line((x-3,55),(x+2,55),GD[2])
        a.part([ell(33,43,13,10)],WH[1:],bias=.15); a.part([ell(40,43,6,6,.5)],BL[2:],bias=.2)
        a.part([ell(27,31,10,9.4)],WH[1:],bias=.2)
        a.part([cap(19,34,7,38,2.8,.8)],GD[2:]); eye(a,25,30,4); cheek(a,28,35)
        a.part([ell(29,22,4,2.6)],RD[2:]); a.part(bez([(44,40),(50,38),(52,34),(50,30)],3,.8),WH[1:],bias=.15)
        return a
    if k==1:
        a.part([cap(37,44,39,54,1.4)],GD[:4]); a.line((35,55),(41,55),GD[2]); a.part(bez([(31,44),(24,46),(28,50),(34,48)],1.4,1.2),GD[:4])
        for p in ([(42,36),(54,34),(58,42),(62,50)],[(42,39),(52,40),(54,48),(56,54)]): a.part(bez(p,4.4,.8),BL[1:],bias=.2)
        a.part([ell(36,38,13,9,.2)],WH[1:],bias=.2); a.part(bez([(30,36),(40,34),(48,38),(52,46)],5,1),WH[1:],bias=.1)
        a.part(bez([(28,38),(16,32),(30,24),(22,16)],5,3.4),WH[1:],bias=.22)
        hx,hy=22,14
    else:
        for d,col in ((-1,WH),(1,WH)):
            for i,(x,y) in enumerate([(30,4),(31,14),(28,24),(22,32)]):
                a.part(bez([(32+d*8,34),(32+d*18,28),(32+d*x,y+8),(32+d*x,y)],5.4-i*.5,.9),col[1:],bias=.22-i*.05)
                a.part([ell(32+d*x,y+1,1.4,2.4)],BL[2:],bias=.25)
        for x in (28,36): a.part([cap(x,44,x,54,1.4)],GD[:4]); a.line((x-3,55),(x+2,55),GD[2])
        a.part(bez([(34,44),(40,52),(48,50),(52,54)],4,.8),BL[1:],bias=.2)
        a.part([ell(32,38,11,10)],WH[1:],bias=.22)
        a.part(bez([(31,32),(26,28),(36,22),(31,17)],4.4,3.4),WH[1:],bias=.24)
        hx,hy=31,15
    a.part([ell(hx,hy,8.6,8)],WH[1:],bias=.28)
    a.part([cap(hx-7,hy+2,hx-19,hy+7,2.6,.6)],GD[2:]); a.part([ell(hx+1,hy-7,4,2.6)],RD[2:])
    eye(a,hx-2,hy,3); cheek(a,hx+1,hy+4)
    if k==2:
        a.poly([(hx-2,hy-8),(hx+1,hy-15),(hx+4,hy-8)],GD[3])
        for x,y,r in [(7,48,4),(57,46,4),(13,6,3),(52,5,3)]: crystal(a,x,y,r)
    return a
# ---- CHIM LAC (Quang + Hoa)
def bolt(a,x,y,s=1):
    a.poly([(x,y),(x+5*s,y),(x+2*s,y+4*s),(x+5*s,y+4*s),(x-2*s,y+11*s),(x,y+6*s),(x-3*s,y+6*s)],GD[4])
    a.line((x+1,y+2),(x-1,y+6),'#ffffff')
def lac(k):
    a=Art(); ped2(a,GD[3],RD[3],[17,20,24][k])
    if k==0:
        for x in (28,37): a.part([cap(x,49,x,54,1.4)],GD[:4]); a.line((x-3,55),(x+2,55),GD[2])
        a.part([ell(33,43,12,10)],TN[1:],bias=.28); a.part([ell(39,44,6,6,.5)],RD[2:],bias=.15)
        a.part([ell(28,31,10,9.4)],TN[1:],bias=.35)
        a.part(bez([(20,33),(14,34),(8,37),(5,40)],2.6,.6),GD[2:]); eye(a,26,30,4); cheek(a,30,35)
        bolt(a,30,13,1); a.part(bez([(43,42),(50,40),(54,36),(52,31)],3,.8),RD[1:],bias=.15)
        return a
    if k==1:
        for p in ([(42,36),(56,26),(58,40),(63,36)],[(43,39),(54,36),(56,50),(62,50)],[(42,34),(50,18),(58,22),(60,14)]): a.part(bez(p,3.8,.8),RD[1:],bias=.15); a.part(bez(p,1.4,.4),GD[2:],bias=.2)
        for x in (30,38): a.part([cap(x,43,x,54,1.5)],GD[:4]); a.line((x-4,55),(x+2,55),GD[2])
        a.part([ell(35,38,13,9,.25)],TN[1:],bias=.3); a.part(bez([(30,36),(42,32),(48,38),(50,46)],5,1),RD[1:],bias=.15)
        a.part(bez([(28,37),(22,32),(22,26),(22,22)],6,4.4),TN[1:],bias=.32)
        hx,hy=22,19
    else:
        for d in (-1,1):
            for i,(x,y) in enumerate([(31,2),(32,13),(30,24),(25,33)]):
                p=[(32+d*8,34),(32+d*16,22),(32+d*x,y+10),(32+d*x,y)]
                a.part(bez(p,5.4-i*.4,.8),(RD if i%2==0 else GD)[1:],bias=.15)
        for p in ([(34,44),(36,54),(48,52),(56,56)],[(30,44),(26,54),(14,52),(8,56)]): a.part(bez(p,3.4,.8),RD[1:],bias=.15); a.part(bez(p,1.2,.4),GD[2:],bias=.2)
        for x in (29,35): a.part([cap(x,45,x,52,1.5)],GD[:4])
        a.part([ell(32,38,10,10)],TN[1:],bias=.34); a.part([ell(32,42,6,6)],CR[1:],rim=False,bias=.1)
        a.part(bez([(32,32),(28,28),(32,24),(30,20)],5,4),TN[1:],bias=.34)
        hx,hy=30,18
    for p in ([(hx+3,hy-4),(hx+12,hy-14),(hx+18,hy-6),(hx+24,hy-10)],[(hx+4,hy-1),(hx+12,hy-6),(hx+16,hy+2),(hx+22,hy)]): a.part(bez(p,2.8,.6),GD[1:],bias=.2)
    a.part([ell(hx,hy,8.6,8)],TN[1:],bias=.38)
    a.part(bez([(hx-6,hy+1),(hx-11,hy+3),(hx-17,hy+6),(hx-20,hy+9)],2.6,.6),GD[2:]); eye(a,hx-2,hy-1,3); cheek(a,hx+1,hy+4)
    if k==1: bolt(a,6,36,1)
    if k==2: bolt(a,6,34,1); bolt(a,55,33,1); spark(a,[(32,3)])
    return a
# ---- KY LAN (Quang + Tho)
def lan(k):
    a=Art(); ped2(a,GD[3],TN[3],[17,21,25][k])
    s=[.72,.88,1.0][k]; cx=36; by=[46,42,40][k]; hx,hy=[(27,34),(24,26),(24,22)][k]
    if k==2:
        for x,y,r in [(9,50,5.4),(56,50,5.4),(16,53,4),(50,53,4)]: a.part([ell(x,y,r,r*.75)],CR[1:],bias=.1)
    t=[(cx+9*s,by),(cx+26*s,by-2),(cx+12*s,by-18*s),(cx+24*s,by-22*s)]
    a.part(bez(t,2.4,1.6),OC[1:],bias=.2); a.part([ell(t[3][0],t[3][1],5*s,6*s,.6)],RD[1:] if k==2 else CR[1:],bias=.1)
    for x in (cx+2,cx+9*s): a.part([cap(x,by,x+2,53,3.4*s,2.6*s)],OC[1:],bias=.1); a.part([ell(x+2,54,3*s,1.8)],BR[1:])
    a.part([ell(cx,by,13*s,9.6*s,-.15)],OC[1:],bias=.22)
    for x,y in [(cx-2,by-4),(cx+5,by-5),(cx+2,by+1),(cx+8,by),(cx-4,by+3)]:
        if k: a.line((x-2,y),(x,y+2),GD[3]); a.line((x,y+2),(x+2,y),GD[3])
    for x in (cx-9*s,cx-2*s): a.part([cap(x,by,x-1,53,3.8*s,3*s)],OC[1:],bias=.25); a.part([ell(x-1,54,3.2*s,1.8)],BR[1:])
    for dx,dy,r in [(9,-5,5),(11,3,5),(8,10,4.4),(2,-10,4.6),(-7,-9,3.6)]:
        a.part([ell(hx+dx*s,hy+dy*s,r*s,r*s)],(RD if k==2 else CR)[1:],bias=.08)
    a.part([ell(hx,hy,11*s+1,10*s+1)],OC[1:],bias=.3); a.part([ell(hx-3*s,hy+6*s,8*s,5*s)],CR[1:],rim=False,bias=.15)
    for d in (-1,1): a.part([cap(hx+d*8*s,hy-6*s,hx+d*14*s,hy-10*s,2.6*s,.8)],OC[1:],bias=.25)
    if k==0: a.part([cap(hx,hy-9,hx,hy-15,2.4,.8)],GD[2:],bias=.2)
    else:
        a.part(bez([(hx-1,hy-9*s),(hx-2,hy-14),(hx,hy-17),(hx+4,hy-18)],2.8,.6),GD[1:],bias=.2)
        if k==2:
            for d in (-1,1): a.part(bez([(hx+d*5,hy-8),(hx+d*9,hy-13),(hx+d*12,hy-12),(hx+d*13,hy-18)],2,.6),GD[1:],bias=.15)
    eyes(a,round(hx-5*s),round(hx+5*s),hy-1,[3,3,4][k]); a.part([ell(hx-1,hy+5*s,2.2,1.5)],BR[1:]); a.line((hx-4,round(hy+8*s)),(hx+2,round(hy+8*s)),OUT); cheek(a,round(hx+6*s),round(hy+5*s))
    if k==2:
        for x0,d in ((hx-6,-1),(hx+6,1)): a.part(bez([(x0,hy+5),(x0+d*8,hy+4),(x0+d*11,hy+10),(x0+d*7,hy+13)],1.4,.5),GD[2:])
        spark(a,[(5,30),(58,8),(8,10)])
    return a
# ---- HUOU THAN (Quang + Moc)
def huou(k):
    a=Art(); ped2(a,GD[3],MS[3],[17,21,25][k])
    s=[.72,.86,.95][k]; cx=37; by=[46,43,42][k]; hx,hy=[(27,34),(24,28),(24,26)][k]
    a.part([ell(cx+13*s,by-5*s,4*s,5*s,.6)],CR[1:],bias=.2)
    for x in (cx+2,cx+9*s): a.part([cap(x,by,x+2,53,2.6*s,1.6)],TN[1:],bias=.15); a.part([ell(x+2,54,2.2,1.5)],BR[1:3])
    a.part([ell(cx,by,12.4*s,8.4*s,-.12)],TN[1:],bias=.28); a.part([ell(cx,by+4*s,8*s,3.6*s)],CR[1:],rim=False,bias=.1)
    for x,y in [(cx-2,by-4),(cx+4,by-5),(cx+8,by-2),(cx+2,by-1),(cx-6,by-2)]: a.px(x,y,'#ffffff'); a.px(x+1,y,'#fff4d0')
    for x in (cx-8*s,cx-2*s): a.part([cap(x,by,x-1,53,3*s,1.8)],TN[1:],bias=.3); a.part([ell(x-1,54,2.4,1.5)],BR[1:3])
    a.part(bez([(cx-8*s,by-2),(cx-12*s,by-8),(hx+2,hy+10),(hx,hy+4)],5*s,4*s),TN[1:],bias=.3)
    if k:
        n=1 if k==1 else 2
        for d in (-1,1):
            main=[(hx+d*4,hy-8),(hx+d*(8+4*n),hy-14),(hx+d*(6+5*n),hy-18),(hx+d*(8+5*n),hy-11-7*n)]
            a.part(bez(main,2.2,.9),BR[1:],bias=.2)
            br=[((hx+d*9,hy-13),(hx+d*7,hy-19-2*n))]+([((hx+d*15,hy-17),(hx+d*22,hy-18)),((hx+d*14,hy-19),(hx+d*11,hy-25))] if n==2 else [])
            for p,q in br: a.part([cap(*p,*q,1.4,.7)],BR[1:],bias=.2); leaf(a,q[0],q[1],d*.6,3.4)
            leaf(a,main[3][0],main[3][1],-d*.6,3.6)
    else:
        for d in (-1,1): a.part([cap(hx+d*3,hy-8,hx+d*5,hy-13,1.8,1)],BR[1:],bias=.2)
        leaf(a,hx+6,hy-15,-.5,3.4)
    for d in (-1,1): a.part([ell(hx+d*12*s,hy-3*s,5.4*s,2.8*s,-d*.5)],TN[1:],bias=.3); a.part([ell(hx+d*12*s,hy-3*s,3*s,1.4*s,-d*.5)],PK[2:],rim=False)
    a.part([ell(hx,hy,10*s+1,9*s+1)],TN[1:],bias=.34); a.part([ell(hx-1,hy+6*s,6*s,4*s)],CR[1:],rim=False,bias=.2)
    eyes(a,round(hx-5*s),round(hx+5*s),hy,[3,3,4][k]); a.part([ell(hx-1,hy+5*s,2,1.4)],BR[:3]); cheek(a,round(hx-9*s),round(hy+5*s)); cheek(a,round(hx+7*s),round(hy+5*s))
    if k==2:
        a.part([ell(hx,hy-10,2.6,3)],GD[2:],bias=.3); a.px(hx-1,hy-11,'#ffffff')
        for x,y in [(6,20),(57,32),(52,46),(8,44)]: a.part([ell(x,y,2.2,2.2)],GD[2:],bias=.35); spark(a,[(x,y)])
    return a
ROWS=[('Trickery · Hồ ly (Quang + Ám)',fox,'fox'),('Ice · Hạc tuyết (Quang + Thủy)',hac,'hac'),('Electricity · Chim Lạc (Quang + Hỏa)',lac,'lac'),('Quark · Kỳ lân (Quang + Thổ)',lan,'lan'),('Life · Hươu thần (Quang + Mộc)',huou,'huou')]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
W=Image.new('RGB',(900,len(ROWS)*298+40),(34,27,20)); d=ImageDraw.Draw(W)
for i,h in enumerate(['Dạng 1','Dạng 2','Dạng 3','Cỡ thật']): d.text(([130,400,670,848][i],20),h,font=f,fill=(243,232,210),anchor='mm')
for r,(n,fn,key) in enumerate(ROWS):
    y=40+r*298; d.text((8,y+16),n,font=f,fill=(255,211,90),anchor='lm')
    d.rectangle((798,y+34,897,y+294),fill=(63,107,52))
    for k in range(3):
        fn(k).save(f'{key}{k+1}'); im=Image.open(f'{key}{k+1}.png').convert('RGBA'); x=k*264
        d.rectangle((x+3,y+34,x+263,y+294),fill=(63,107,52)); b=im.resize((256,256),0); W.paste(b,(x+5,y+36),b)
        s=im.resize((60,60),Image.LANCZOS); W.paste(s,(818,y+50+k*80),s)
W.save('dot 1 he Quang.png')
