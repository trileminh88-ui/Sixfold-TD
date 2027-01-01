exec(open('fix.py').read().split("for n,f in dict(")[0])
import math
from PIL import Image,ImageDraw,ImageFont
def base(kind):
    a=Art(); ped(a,BL[3],[20,22,23][kind])
    if kind==0: a.part([ell(32,53.5,18,3.6)],BL[1:4],rim=False)
    return a
def img(a):
    a.save('_t'); return Image.open('_t.png').convert('RGBA')
# thay doi tung phan theo w (vay, duoi) va m (ha mieng)
src=open('fix.py').read(); CA=src[src.index('def ca1'):src.index('def ngua2')]
g1=CA[:CA.index('def ca2')].replace('def ca1():','def ca1(w=0,m=0):').replace('a=Art(); ped(a,BL[3],20); a.part([ell(32,53.5,18,3.6)],BL[1:4],rim=False)','a=Art()')
g1=g1.replace('[cap(42,39,56,28,3,3.4)]','[cap(42,39,56,28+w,3,3.4)]').replace('cap(42,40,56,50,3,3.4)','cap(42,40,56,50+w,3,3.4)').replace('(57,27),(52,39),(57,51)','(57,27+w),(52,39+w//2),(57,51+w)')
g1=g1.replace('(36,49),(34,52)],3,1)','(36,49-w),(34,52-w)],3,1)').replace('a.line((13,42),(17,43),OUT)','\n    if m: a.part([ell(14,42,2.6,2.8)],["#5a0c20"]*2,rim=False,flat=0)\n    else: a.line((13,42),(17,43),OUT)\n    ')
g1=g1.replace('    for x,y in [(9,30),(7,35)]: a.part([ell(x,y,1.8,1.8)],BL[2:],bias=.2)\n','')
g2=CA[CA.index('def ca2'):].replace('def ca2():','def ca2(w=0,m=0):').replace('a=Art(); ped(a,BL[3],22)','a=Art()')
g2=g2.replace('(57,34),(51,43),(55,55)','(57,34+w),(51,43+w//2),(55,51+w)').replace('(33,46),(38,45)],3,.8)','(33,46-w),(38,45-w)],3,.8)').replace('a.line((11,32),(15,34),OUT); cheek(a,21,33)','\n    if m: a.part([ell(12,33,2.6,2.8)],["#5a0c20"]*2,rim=False,flat=0)\n    else: a.line((11,32),(15,34),OUT)\n    cheek(a,21,33)')
i=g2.index('    for x in (9,55)'); j=g2.index('    # than ca cheo'); g2=g2[:i]+g2[j:]
exec(g1); exec(g2)
from helpers import TE,splash
ws=open('w5r3.py').read(); g3=ws[ws.index('def form3():'):ws.index("form3().save('W3e')")]
g3=g3.replace('def form3():','def ca3(w=0,m=0):').replace('a=Art(); base(a)','a=Art()')
g3=g3.replace('(56,8),(62,18),(56,28)','(56+w,8),(62+w,18),(56,28)').replace("a.part([ell(16,36,7,2.4)],CR[1:],rim=False)","a.part([ell(16,36+m*2,7,2.4)],CR[1:],rim=False)\n    if m: a.part([ell(13,34,6,3)],['#5a0c20']*2,rim=False,flat=0)")
g3=g3.replace('    a.part([ell(8,49,4.6,4.6)],RD[1:],bias=.2); a.px(6,47,"#ffffff"); a.px(7,47,"#ffffff")\n','    a.part([ell(8,49-w,4.6,4.6)],RD[1:],bias=.2); a.px(6,47-w,"#ffffff")\n').replace('    splash(a,57,0); return a','    return a')
ns={}; exec('from helpers import *\n'+ws[ws.index('def eye_s'):ws.index('def R(a)')]+g3, ns); ca3=ns['ca3']
def gate():
    a=Art()
    for x in (9,55): a.part([cap(x,14,x,51,3.4)],ST[1:])
    a.part([cap(6,11,58,11,3)],RD[1:])
    a.part(bez([(6,11),(1,11),(1,8),(2,5)],2,.8),GD[1:]); a.part(bez([(58,11),(63,11),(63,8),(62,5)],2,.8),GD[1:]); a.part([ell(32,11,5,4.4)],GD,bias=.1)
    return img(a)
GATE=gate()
def waves(t):
    a=Art()
    for x in (19,44): a.part([ell(x,53+(t%8<4 and x<30 or t%8>=4 and x>30),8,3)],BL[2:])
    return img(a)
C_EDGE,C_MID,C_LIT,C_FOAM,C_W=(28,104,184,255),(58,168,232,255),(140,220,250,255),(214,246,255,255),(255,255,255,255)
def M(): m=Image.new('L',(W_,H_),0); return m,ImageDraw.Draw(m)
def paint(s,m):
    p=m.load(); q=s.load()
    for y in range(H_):
        for x in range(W_):
            if not p[x,y]: continue
            on=lambda a,b: 0<=a<W_ and 0<=b<H_ and p[a,b]
            if not(on(x-1,y) and on(x+1,y) and on(x,y+1)): c=C_EDGE
            elif not on(x,y-1): c=C_FOAM
            elif not on(x,y-2): c=C_LIT
            else: c=C_MID
            q[x,y]=c
def drop(d,x,y,big=0):
    if big: d.polygon([(x,y-3),(x+2,y),(x+1,y+2),(x-1,y+2),(x-2,y)],fill=C_MID,outline=C_EDGE); d.point((x-1,y),fill=C_W)
    else: d.point((x,y),fill=C_FOAM); d.point((x,y+1),fill=C_LIT); d.point((x,y+2),fill=C_MID)
def ripple(s,x,y,r,a):
    lay=Image.new('RGBA',(W_,H_)); ImageDraw.Draw(lay).ellipse([x-r,y-r*.4,x+r,y+r*.4],outline=C_FOAM[:3]+(max(0,a),),width=1); s.alpha_composite(lay)
def crown(s,d,x,y,u,size):
    h=size*math.sin(min(1,u*1.25)*math.pi)
    if h>1:
        m,md=M()
        for dx,k in ((-1,.55),(-.55,.85),(0,1),(.55,.8),(1,.5)):
            bx=x+dx*size*.7*(.5+u); tip=(bx+dx*size*.45*u,y-h*k)
            md.polygon([(bx-2.5,y+2),tip,(bx+2.5,y+2)],fill=255)
        md.ellipse([x-size*(.5+u*.5),y-1,x+size*(.5+u*.5),y+4],fill=255); paint(s,m)
    for a in range(9):
        an=math.pi*(1+a/8); dist=size*(.5+u*1.3)
        drop(d,int(x+dist*math.cos(an)),int(y+dist*.9*math.sin(an)+u*u*size*.9),a%3==0 and u<.6)
def bubble(d,x,y,r):
    d.ellipse([x-r,y-r,x+r,y+r],fill=C_MID,outline=C_EDGE)
    if r>=2: d.arc([x-r+1,y-r+1,x+r-1,y+r-1],20,140,fill=C_LIT); d.rectangle([x-r//2-1,y-r//2-1,x-r//2,y-r//2],fill=C_W)
def creep(d,x,y,hit):
    c='#ffffff' if hit else '#c83218'; s='#ffffff' if hit else '#6e140f'
    d.ellipse([x-9,y+3,x+9,y+8],fill='#2a4a26')
    d.ellipse([x-8,y-7,x+8,y+6],fill=s,outline='#24101c'); d.ellipse([x-7,y-7,x+5,y+3],fill=c)
    for dx in (-4,2): d.rectangle([x+dx,y-3,x+dx+2,y],fill='#180c24')
MOUTH=[(13,42),(12,33),(10,33)]
W_,H_=140,76; N_=24
def frame(k,t):
    s=Image.new('RGBA',(W_,H_),(63,107,52,255)); d=ImageDraw.Draw(s); ox,oy=70,8
    m=1 if 10<=t<=16 else 0
    w=[0,1,2,1,0,-1,-2,-1][t%8]
    bob=[0,0,-1,-1,-1,-1,0,0][(t//1)%8] if k!=1 else [0,-1,-2,-3,-3,-2,-1,0][t%8]
    rx={10:1,11:2,12:3,13:-3,14:-2,15:-1}.get(t,0)
    s.alpha_composite(img(base(k)),(ox,oy))
    if k==1: s.alpha_composite(GATE,(ox,oy))
    fn=(ca1,ca2,ca3)[k]
    s.alpha_composite(img(fn(w,m)),(ox+rx,oy+bob))
    if k==1: s.alpha_composite(waves(t),(ox,oy))
    d=ImageDraw.Draw(s)
    tx,ty=18,52; creep(d,tx,ty,t in (19,20))
    mx,my=ox+MOUTH[k][0]-2,oy+MOUTH[k][1]+bob
    if k==0:
        if t in (10,11,12): bubble(d,mx-1,my,t-8)
        if 13<=t<=18:
            u=(t-12)/7; pos=lambda v:(int(mx+(tx-mx)*v),int(my+(ty-my)*v-12*math.sin(v*math.pi)))
            bubble(d,*pos(u),4+t%2)
            for j,(r,lag) in enumerate(((2,.14),(1,.26))):
                if u-lag>0: x,y=pos(u-lag); bubble(d,x,y+(3 if j else -3),r)
        if 19<=t<=23:
            u=(t-19)/5; ripple(s,tx,ty+5,8+u*10,int(255*(1-u))); crown(s,d,tx,ty+3,u,11)
    if k==1:
        if t in (10,11,12): bubble(d,mx-1,my,t-9)
        if 13<=t<=18:
            u=(t-12)/6; pos=lambda v:(mx+(tx-mx)*v, my+(ty-my)*v-16*math.sin(v*math.pi))
            m,md=M()
            for j in range(40):
                v=u-j*.009
                if v<0: break
                x,y=pos(v); r=6.4*(1-j/40)**.8; md.ellipse([x-r,y-r,x+r,y+r],fill=255)
            x,y=pos(u); md.polygon([(x+2,y-5),(x-6,y-7),(x-9,y-2),(x-6,y-3),(x-3,y+1),(x,y+5)],fill=255); paint(s,m)
            d.arc([x-5,y-5,x+3,y+3],100,290,fill=C_W)
            for j in (3,7,11):
                v=u-j*.03
                if v>0: x,y=pos(v); drop(d,int(x),int(y+5+j%3))
        if 19<=t<=23:
            u=(t-19)/5; ripple(s,tx,ty+5,10+u*14,int(255*(1-u))); crown(s,d,tx,ty+3,u,17)
    if k==2:
        if t in (10,11,12):
            r=t-8; bubble(d,mx-2,my,r)
            for a_ in range(4):
                an=a_*math.pi/2+t; drop(d,int(mx-2+(r+5)*math.cos(an)),int(my+(r+5)*math.sin(an)))
        if 13<=t<=19:
            L=min(1,(t-12)/3); tail=max(0,(t-17)/3)
            pos=lambda v:(mx+(tx-mx)*v, my+(ty-my)*v+math.sin(v*9-t*1.7)*2.4*v)
            m,md=M(); m2,md2=M()
            for j in range(90):
                v=j/89
                if v>L or v<tail: continue
                x,y=pos(v); r=1.6+3.2*v+math.sin(v*20-t*2.2)*.5
                md.ellipse([x-r,y-r,x+r,y+r],fill=255)
                ph=v*11-t*2.4; y2=y+math.sin(ph)*(r+1.2)
                if math.cos(ph)>-.2: md2.ellipse([x-1.1,y2-1.1,x+1.1,y2+1.1],fill=255)
            paint(s,m); paint(s,m2)
            for j in range(9):
                v=(j*.11+t*.09)%1
                if tail<v<L: x,y=pos(v); d.line([(x,y-1),(x+3,y-1)],fill=C_W)
        if 16<=t<=23:
            u=(t-16)/8; ripple(s,tx,ty+6,10+u*18,int(255*(1-u)))
            if u>.2: ripple(s,tx,ty+6,(u-.2)*22+6,int(255*(1-u)))
            h=int(30*math.sin(min(1,u*1.2)*math.pi))
            if t>=18 and h>3:
                m,md=M()
                md.polygon([(tx-7,ty+6),(tx-3,ty-h*.4),(tx-6,ty-h*.75),(tx-1,ty-h*.62),(tx+1,ty-h),(tx+4,ty-h*.55),(tx+7,ty-h*.7),(tx+4,ty-h*.3),(tx+8,ty+6)],fill=255)
                md.ellipse([tx-10,ty+2,tx+10,ty+9],fill=255); paint(s,m)
                d.line([(tx-1,ty-h*.5),(tx,ty)],fill=C_FOAM)
            if t>=18: crown(s,d,tx,ty+4,(t-18)/6,11)
    return s
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
frames=[]
names=['Dạng 1 · Phun bóng nước','Dạng 2 · Quất dải sóng','Dạng 3 · Rồng phun nước']
for t in range(N_):
    S=Image.new('RGB',(700,3*416+4),(34,27,20)); d=ImageDraw.Draw(S)
    for k in range(3):
        y=k*416; d.text((12,y+18),names[k],font=f,fill=(255,211,90),anchor='lm')
        S.paste(frame(k,t).resize((700,380),0).convert('RGB'),(0,y+36))
    frames.append(S)
frames[0].save('ca chep dong.gif',save_all=True,append_images=frames[1:],duration=80,loop=0)
sheet=Image.new('RGB',(700*4,1252))
for i,t in enumerate((0,12,16,20)): sheet.paste(frames[t],(i*700,0))
sheet.resize((1400,626)).save('check.png')
