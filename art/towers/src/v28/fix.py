exec(open('q.py').read().split("render('don danh 1'")[0])
src=open('../v27/e.py').read().split("for n,s in (('g1'")[0]
def cut(s,a):
    assert a in s,a; return s.replace(a,'pass')
for line in ("a.ln([(49,3),(37,30)],OUT,4); a.ln([(49,3),(37,30)],STEEL[1],2); a.ln([(48,3),(40,21)],STEEL[2])",
             "a.limb([(39,23),(44,22),(45,13)],3,SKIN); a.el([43,10,47,14],SKIN)",
             "a.ln([(45,28),(54,3)],OUT,4); a.ln([(45,28),(54,3)],STEM[1],2); a.ln([(45,27),(54,2)],STEM[2])",
             "a.limb([(38,19),(45,23),(48,21)],4,SKIN); a.el([46,19,51,24],SKIN)",
             "staff(a,14,18,54,0)","staff(a,12,11,51,1)"):
    src=cut(src,line)
src=src.replace("for x,y in ((47,22),(49,16),(51,11)):","for x,y in ():").replace("for x,y,dx,dy in L:","for x,y,dx,dy in ():")
src=cut(src,"a.limb([(23,ty+2),(17,ty+7),(14,ty+6)],4,SKIN); a.el([12,ty+4,17,ty+9],SKIN); a.ln([(17,ty+4),(19,ty+7)],BRZ[2],2)")
src=cut(src,"a.limb([(23,ty+2),(16,ty+6),(12,ty+4)],5,SKIN); a.el([10,ty+2,15,ty+7],SKIN); a.ln([(17,ty+3),(19,ty+7)],BRZ[2],2)")
src=src.replace("ty=hero(a,30,55,0)","ty=hero(a,30,55,0); TY[0]=ty").replace("ty=hero(a,32,50,1)","ty=hero(a,32,50,1); TY[1]=ty")
NS={'TY':{}}; exec(src,NS)
BARE={}
for n,fn in (('g','giong'),('s','sontinh')):
    for k in (0,1):
        NS[fn](k).save(f'bare_{n}{k+1}'); BARE[n,k]=Image.open(f'bare_{n}{k+1}.png').convert('RGBA')
A,SKIN,BRZ,OUT,C=NS['A'],NS['SKIN'],NS['BRZ'],NS['OUT'],NS['C']
def layer():
    a=A(); a.im=Image.new('RGBA',(W_,H_)); a.d=ImageDraw.Draw(a.im); return a
def stamp(s,a):
    al=a.im.split()[3]; edge=al.filter(ImageFilter.MaxFilter(3))
    o=Image.new('RGBA',(W_,H_),OUT); o.putalpha(Image.eval(edge,lambda v:255 if v>127 else 0))
    s.alpha_composite(o); s.alpha_composite(a.im)
def pol(p,ang,r): return (p[0]+r*math.cos(math.radians(ang)),p[1]+r*math.sin(math.radians(ang)))
def flame(d,x,y,h,w,ph):
    for sc,col in ((1,'#b41c10'),(.72,'#f4601c'),(.45,'#ffc830'),(.22,'#fff4b0')):
        hh=h*sc*(1+.12*math.sin(ph*2.1+x)); ww=w*sc; lean=2.5*math.sin(ph*1.7+x*.3)*sc
        d.polygon([(x-ww,y),(x-ww*.9,y-hh*.35),(x-ww*.3+lean,y-hh*.6),(x+lean*1.6,y-hh),(x+ww*.35,y-hh*.55),(x+ww*.95,y-hh*.7),(x+ww*.85,y-hh*.25),(x+ww,y),(x,y+2*sc)],fill=C(col))
# ================= Thanh Giong
KEY={10:(-40,22,0,(0,-1)),11:(-22,28,-6,(2,-2)),12:(-8,34,-14,(4,-1)),13:(-132,24,24,(-2,0)),14:(-160,60,30,(-7,-1)),
     15:(-216,68,26,(-10,7)),16:(-212,68,-8,(-10,8)),17:(-214,68,0,(-10,8)),18:(-205,62,-14,(-9,5)),19:(-170,52,-24,(-7,1)),20:(-125,42,-16,(-3,-2)),21:(-90,32,-6,(0,-1))}
def bamboo(a,hand,ang,L,lag,k,t):
    d=a.d; n=24
    pts=[]
    for i in range(-3,n+1):
        u=i/n; pts.append(pol(hand,ang+lag*max(0,u)**2,L*u))
    w=3+k
    d.line(pts,fill=C('#4c8c24'),width=w,joint='curve')
    d.line([(x,y-1) for x,y in pts],fill=C('#a4d04c'),width=1)
    for i in range(7,len(pts)-2,5):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; L2=math.hypot(x1-x0,y1-y0) or 1; nx,ny=-(y1-y0)/L2*(w/2+1),(x1-x0)/L2*(w/2+1)
        d.line([(x0-nx,y0-ny),(x0+nx,y0+ny)],fill=C('#e4dc78'),width=1)
        d.line([(x1-nx*.6,y1-ny*.6),(x1+nx*.6,y1+ny*.6)],fill=C('#1c4a1c'),width=1)
    end=ang+lag
    spots=[(pts[-1],(0,38,-42))]+[(pts[int(len(pts)*.74)],(70,-75) if k else (65,))]
    for p,fan in spots:
        for j,off in enumerate(fan):
            an=end+off+lag*.3; ln=11+2*k-j
            tip=pol(p,an,ln); l=pol(pol(p,an,ln*.45),an+90,2.2); r=pol(pol(p,an,ln*.45),an-90,2.2)
            d.polygon([p,l,tip,r],fill=C('#6cbc34'),outline=C('#1c4a1c'))
            d.line([p,pol(p,an,ln*.7)],fill=C('#c8ec70'))
def fx_giong(s,k,t,body):
    tg=[(46,64),(62,68),(78,62)]
    hit=t in (15,16,18,20)
    for i,p in enumerate(tg):
        creep(s,*p,hit and (t<17),-5 if t in (16,17) else 0)
    dy=-3 if 11<=t<=13 else (2 if t in (15,16) else 0); dx=2 if 11<=t<=12 else (-4 if 14<=t<=18 else 0)
    d=ImageDraw.Draw(s)
    if t in KEY:
        ang,L,lag,(hx,hy)=KEY[t]
        ox,oy=86+dx,10+dy
        sh=(ox+(39 if k==0 else 38),oy+(23 if k==0 else 20))
        hand=(ox+43+hx,oy+19+hy)
        body_im=BARE['g',k]
        lay=Image.new('RGBA',(W_,H_+16)); lay.alpha_composite(body_im.crop((0,0,64,50)),(86+dx,10+dy+8))
        s.alpha_composite(body_im.crop((0,46,64,64)),(86,56)); s.alpha_composite(lay.crop((0,8,W_,8+H_)))
        if t in (14,15):
            for r,col in ((62,'#eafcc0'),(52,'#a4d04c')):
                d.arc([hand[0]-r,hand[1]-r,hand[0]+r,hand[1]+r],150 if t==15 else 200,215 if t==15 else 285,fill=C(col),width=2 if r==62 else 1)
        a=layer(); bamboo(a,hand,ang,L,lag,k,t)
        a.limb([sh,((sh[0]+hand[0])/2+3,(sh[1]+hand[1])/2+3),hand],3+k,SKIN); a.el([hand[0]-2,hand[1]-2,hand[0]+2,hand[1]+2],SKIN)
        stamp(s,a)
    else:
        body(0,0)
    d=ImageDraw.Draw(s)
    if t>=15:
        u=(t-15)/8; cx,cy=70,66
        # dat nut ruc lua
        R=(34+10*k)*min(1,u*3+.35)
        if t<23:
            for i,an in enumerate((10,55,130,180,230,325)):
                p1=(cx+R*.55*math.cos(math.radians(an))+(3 if i%2 else -3),cy+R*.2*math.sin(math.radians(an))); p2=(cx+R*math.cos(math.radians(an)),cy+R*.34*math.sin(math.radians(an)))
                d.line([(cx,cy),p1,p2],fill=C('#2a1008'),width=3); d.line([(cx,cy),p1,p2],fill=C('#ff8c1c' if t<20 else '#a43410'),width=1)
        if t<=18:
            r=12+(t-15)*(12+3*k)
            d.ellipse([cx-r,cy-r*.34,cx+r,cy+r*.34],outline=C('#ffd848'),width=2)
        if t==15: star(d,(76,62),14+3*k,C('#ffd848'))
        if t>=16:
            g=[.7,1,.95,.85,.7,.52,.34,.16][t-16]
            for i,(x,y) in enumerate(((40,66),(54,70),(62,62),(72,70),(86,65))+(((30,68),(94,68)) if k else ())):
                flame(d,x,y+2,(17+5*k-(i%3)*3)*g,(5+k)*max(.5,g),t*1.4+i)
            for i in range(7):
                x=34+i*10+3*math.sin(i*2+t); y=58-((t-16)*5+i*7)%30
                d.rectangle([x,y,x+1,y+1],fill=C('#ffc830' if i%2 else '#f4601c'))
    if t in (16,17):
        for x,y,r in ((95,68,4),(101,71,3),(143,69,4),(136,72,3)):
            r+=t-16
            d.ellipse([x-r,y-r*.7,x+r,y+r*.7],fill=C('#d8c8a0'),outline=C('#8c745c'))
# ================= Son Tinh
def crag(d,x,y,H,w):
    if H<2: return
    peaks=((-w*.55,.62,w*.55),(w*.5,.74,w*.55),(0,1,w*.7))
    for ox,hh,ww in peaks:
        px,ph=x+ox,H*hh
        top=(px+1,y-ph)
        d.polygon([(px-ww,y),(px-ww*.55,y-ph*.5),top,(px+ww*.4,y-ph*.6),(px+ww,y),],fill=C('#8c6c4c'),outline=C('#2a1a10'))
        d.polygon([top,(px+ww*.4,y-ph*.6),(px+ww-1,y-1),(px+1,y-1),(px+2,y-ph*.45)],fill=C('#5c4430'))
        d.line([(px-ww*.5,y-ph*.48),top],fill=C('#d4b488'))
        if ph>8: d.polygon([(px-ww*.28,y-ph*.72),top,(px+ww*.22,y-ph*.76),(px+1,y-ph*.68),(px-2,y-ph*.74)],fill=C('#74b444'))
def staff(a,hand,ang,k):
    butt=pol(hand,ang,-10); head=pol(hand,ang,22+4*k)
    a.ln([butt,head],BRZ[0],3+k); a.ln([butt,head],BRZ[1],1+k)
    c=pol(head,ang,2); r=3+k
    a.d.ellipse([c[0]-r,c[1]-r,c[0]+r,c[1]+r],fill=BRZ[1],outline=BRZ[0]); a.d.ellipse([c[0]-1,c[1]-1,c[0]+1,c[1]+1],fill=C('#c8ff70'))
    return c
# (dx tay, dy tay, goc gay) so voi vai
POSE={0:(-9,4,-90),1:(-9,4,-90),2:(-9,4,-90),10:(-7,-3,-84),11:(-5,-8,-72),12:(-13,6,-232),13:(-14,9,-238),14:(-14,9,-238),15:(-14,9,-238),16:(-14,9,-238),17:(-14,9,-238),18:(-14,9,-238),19:(-12,7,-225),20:(-10,4,-150),21:(-9,4,-110)}
def fx_sontinh(s,k,t,body):
    tg=[(22,62),(44,66),(66,60)] if k else [(34,62),(60,65)]
    up=0
    if 14<=t<=19: up=[3,8,9,9,7,3][t-14]
    d=ImageDraw.Draw(s)
    dx,dy,ang=POSE.get(t,POSE[0])
    ty=NS['TY'][k]
    bd=-2 if t in (10,11) else (2 if 12<=t<=15 else 0)
    sh=(86+23,10+ty+2+bd)
    hand=(sh[0]+dx,sh[1]+dy)
    for p in tg:
        y=p[1]-up
        creep(s,p[0],y,t==14)
        if t<14:   # giap sat tren dau quai
            d.pieslice([p[0]-8,y-10,p[0]+8,y+4],180,360,fill=C('#aab4cc'),outline=C('#262a3c'))
            d.line([(p[0]-7,y-3),(p[0]+7,y-3)],fill=C('#5c6484'),width=2); d.line([(p[0]-4,y-7),(p[0]-1,y-9)],fill=C('#f0f4ff'))
    lay=Image.new('RGBA',(W_,H_+16)); im=BARE['s',k]
    lay.alpha_composite(im.crop((0,0,64,50)),(86,10+bd+8))
    s.alpha_composite(im.crop((0,46,64,64)),(86,56)); s.alpha_composite(lay.crop((0,8,W_,8+H_)))
    a=layer(); gem=staff(a,hand,ang,k)
    a.limb([sh,((sh[0]+hand[0])/2,(sh[1]+hand[1])/2+4),hand],4+k,SKIN); a.el([hand[0]-2,hand[1]-2,hand[0]+3,hand[1]+3],SKIN)
    stamp(s,a); d=ImageDraw.Draw(s)
    if t in (10,11): star(d,(int(gem[0]),int(gem[1])),3+2*(t-10),C('#c8ff70'))
    if t==12: star(d,(int(gem[0]),min(70,int(gem[1]))),9,C('#e8ffb0'))
    if 12<=t<=16:   # vet nut chay tu gay toi quai
        start=(min(96,gem[0]),min(70,gem[1]+2))
        path=[start,(82,69),(74,65),(66,69),(56,66),(46,70),(36,66),(26,68),(20,65)]
        n=2+(t-12)*4
        pts=path[:min(len(path),n+(0 if k else -2))]
        if len(pts)>1:
            d.line(pts,fill=C('#2a1a10'),width=3); d.line(pts,fill=C('#b8f458' if t<15 else '#6c8c30'),width=1)
    if t>=14:
        H=[9,19,23,22,22,22,22,16,9,3][t-14]*(1.15 if k else 1)
        for i,p in enumerate(tg):
            base=p[1]+11
            d.ellipse([p[0]-12,base-3,p[0]+12,base+3],fill=C('#4a3420'))
            crag(d,p[0],base,H,11+2*k)
    if 15<=t<=19:
        u=(t-15)/5
        for p in tg:
            for i in range(5):
                an=190+i*40; R=7+u*17
                x,y=pol((p[0],p[1]-12),an,R); y+=u*u*18
                c=pol((x,y),t*60+i*70,3.5); e=pol((x,y),t*60+i*70+130,3); f=pol((x,y),t*60+i*70+240,2.5)
                d.polygon([c,e,f],fill=C('#d4dcf0'),outline=C('#262a3c'))
    if 17<=t<=22:
        for p in tg:
            x,y=p[0],p[1]-24-(1 if t%2 else 0)
            d.polygon([(x-5,y-5),(x+5,y-5),(x+5,y),(x,y+6),(x-5,y)],fill=C('#e04030'),outline=C('#fff0d0'))
            d.line([(x-1,y-5),(x+1,y-1),(x-1,y+1),(x,y+5)],fill=C('#2a0c0c'),width=2)
CFG[0]=CFG[0][:3]+(fx_giong,); CFG[1]=CFG[1][:3]+(fx_sontinh,)
render('don danh 1',CFG[:4])
