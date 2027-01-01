exec(open('d1.py').read().split("ROWS=[")[0])
MEO=['#0e0816','#1c1230','#2c1e48','#443070','#7460ac']
TIA=['#2c0830','#521256','#7e2080','#aa3ca0','#dc6cc4']
TT=['#2c140c','#562c18','#844a24','#b07034','#dca054']
DOI=['#160a28','#2e1c48','#4c346e','#705098','#a07cc4']
RC=['#30160a','#582c14','#884c24','#b4743a','#e2a662']
FL=['#5a0c14','#a41c14','#e4441c','#ff8424','#ffd040']
ST2=['#7c88a8','#aab8d0','#d4e0ee','#f0f6fc','#ffffff']
def clip(a,H,fn):
    old=dict(a.g); fn()
    for p in list(a.g):
        if p not in H:
            if p in old: a.g[p]=old[p]
            else: del a.g[p]
def flame(a,x,y,h,w,lean=0):   # ngon lua: vien toi, loi sang
    a.part(bez([(x,y),(x-w*.4,y-h*.45),(x+w*.5+lean,y-h*.6),(x+lean,y-h)],w*.62,.5),FL[1:],bias=.22)
    a.part(bez([(x,y+.5),(x-w*.2,y-h*.3),(x+w*.25+lean*.6,y-h*.4),(x+lean*.5,y-h*.62)],w*.3,.3),FL[3:],bias=.3,rim=False)
    a.part([ell(x,y,w*.6,w*.55)],FL[1:],bias=.25,rim=False); a.part([ell(x,y+.5,w*.32,w*.3)],FL[3:],bias=.3,rim=False)
def drop(a,x,y,r,ramp):
    a.part([cap(x,y,x,y-r*2,r,.3)],ramp,bias=.3); a.px(int(x-r*.4),int(y-r*.4),'#ffffff')
def puff(a,x,y,r):
    a.part([ell(x,y,r,r*.85),ell(x+r*.9,y+r*.25,r*.7,r*.6),ell(x-r*.9,y+r*.3,r*.65,r*.55)],ST2[1:],bias=.3)
def neko_eye(a,x,y,r):
    a.part([ell(x,y,r+.6,r)],GD[2:],bias=.35)
    a.line((x,y-r+1),(x,y+r-1),OUT); a.line((x+1,y-r+1),(x+1,y+r-1),OUT); a.px(x-2,y-1,'#ffffff')
# ---- MEO MUN (Am + Hoa)
def cat_head(a,hx,hy,s,er):
    for d in (-1,1):
        a.part([cap(hx+d*7*s,hy-4*s,hx+d*11*s,hy-14*s,4.8*s,.5)],MEO,bias=.16)
        a.part([cap(hx+d*7.6*s,hy-6*s,hx+d*10*s,hy-11*s,2*s,.4)],PK[1:],rim=False)
    a.part([ell(hx,hy,11.5*s,10*s),cap(hx-10*s,hy+3*s,hx+10*s,hy+3*s,3.4*s)],MEO,bias=.24)
    neko_eye(a,round(hx-5*s),round(hy),er); neko_eye(a,round(hx+5*s),round(hy),er)
    a.part([ell(hx,hy+5*s,1.6,1.2)],PK[2:],rim=False)
    y=round(hy+7.4*s); a.line((hx-2,y),(hx,y-1),PK[1]); a.line((hx,y-1),(hx+2,y),PK[1])
    for d in (-1,1):
        for dy in (4,7): a.line((round(hx+d*8*s),round(hy+dy*s)),(round(hx+d*15*s),round(hy+(dy-1.4)*s)),MEO[4])
def meo(k):
    a=Art(); ped2(a,PU[3],RD[3],[17,21,24][k])
    if k==0:
        a.part(bez([(40,50),(54,54),(54,42),(48,38)],3,2.4),MEO,bias=.2); flame(a,48,38,10,6,1)
        a.part([ell(32,47,9,8)],MEO,bias=.16)
        for x in (28,36): a.part([cap(x,46,x,54,2.8,3)],MEO,bias=.26)
        a.part([ell(32,45,3.4,4)],MEO[3:],rim=False)
        cat_head(a,32,33,1.0,3); cheek(a,22,38); cheek(a,41,38)
    elif k==1:
        a.part(bez([(46,40),(60,40),(60,24),(50,18)],3.4,2.4),MEO,bias=.2); flame(a,50,18,13,7.5,-1)
        for x,fx in ((44,50),(30,33)): a.part(bez([(x,40),(x+5,45),(x+3,50),(fx-2,53)],3.6,2.2),MEO,bias=.04); a.part([ell(fx-2,54,3,1.8)],MEO,bias=.1)
        a.part(bez([(22,40),(28,28),(42,28),(47,40)],7.6,7.6),MEO,bias=.18)
        for x,fx in ((42,39),(23,17)): a.part(bez([(x,40),(x+2,45),(x-2,50),(fx,53)],4,2.4),MEO,bias=.24); a.part([ell(fx-1,54,3.4,2)],MEO,bias=.3)
        a.part([ell(24,39,6,6.6)],MEO,bias=.2)
        cat_head(a,21,29,.92,3); cheek(a,13,34); cheek(a,29,34)
        a.poly([(20,21),(23,22),(22,24)],FL[4]); a.px(21,22,FL[4]); a.px(22,23,'#ffffff')
    else:
        for p,fx,fy,l in (([(40,46),(56,48),(59,32),(51,26)],51,26,-2),([(40,50),(52,58),(61,46),(55,40)],55,40,1)):
            a.part(bez(p,4,2.8),MEO,bias=.2); flame(a,fx,fy,15,8.6,l)
        a.part([ell(34,43,11,11)],MEO,bias=.16)
        for x in (24,44): a.part([ell(x,49,6,6)],MEO,bias=.18); a.part([ell(x,54,4,2)],MEO,bias=.3)
        for x in (29,37): a.part([cap(x,40,x,53,3,3.2)],MEO,bias=.28); a.part([ell(x,54,3.6,2)],MEO,bias=.34)
        a.part([ell(33,39,5,6)],MEO[3:],rim=False)
        cat_head(a,32,23,1.08,4)
        a.part(bez([(23,32),(27,38),(39,38),(43,32)],1.6,1.6),FL[1:]); a.part([ell(33,38,3,3.2)],GD[2:],bias=.3)
        a.part([ell(32,15,2.4,2.8)],FL[2:],bias=.3); a.px(31,14,'#ffffff')
        flame(a,8,34,11,6.4); flame(a,9,52,8,4.6); flame(a,50,11,7,4); spark(a,[(8,10),(16,45)],'#ff8424')
    return a
# ---- COC TIA (Am + Thuy)
def toad(a,cx,cy,s,er):
    for d in (-1,1):
        a.part([ell(cx+d*13*s,cy+5*s,7*s,8*s,d*.5)],TIA,bias=.12)
        a.part([ell(cx+d*16*s,54,5.4*s,2.2)],TIA,bias=.22)
    a.part([ell(cx,cy,14*s,12*s),ell(cx,cy+4*s,15.6*s,8*s)],TIA,bias=.2)
    for d in (-1,1): a.part([ell(cx+d*7.4*s,cy-10*s,5.6*s,5.6*s)],TIA,bias=.28)
    a.part([ell(cx,cy+8*s,9*s,4.4*s)],CR[1:],bias=.12)
    for d in (-1,1): eye(a,round(cx+d*7.4*s),round(cy-10*s),er); cheek(a,round(cx+d*11*s-1),round(cy-1))
    a.line((round(cx-9*s),round(cy-1*s)),(round(cx-5*s),round(cy+1.6*s)),OUT); a.line((round(cx-5*s),round(cy+1.6*s)),(round(cx+5*s),round(cy+1.6*s)),OUT); a.line((round(cx+5*s),round(cy+1.6*s)),(round(cx+9*s),round(cy-1*s)),OUT)
    for d in (-1,1):
        x=cx+d*7*s; a.part([cap(x,cy+6*s,x+d*1,53,2.6*s,2.2*s)],TIA,bias=.24)
        for dx in (-2.4,0,2.4): a.part([ell(x+d*1+dx*s,54,1.5,1.4)],TIA,bias=.34)
def warts(a,pts,s=1):
    for x,y,r in pts: a.part([ell(x,y,r,r*.9)],TE[1:],bias=.3)
def coc(k):
    a=Art(); ped2(a,PU[3],BL[3],[17,22,25][k])
    if k==0:
        toad(a,32,45,.74,3); warts(a,[(27,39,1.4),(39,42,1.2),(23,46,1.3)])
        drop(a,49,34,2.6,TE[1:])
    elif k==1:
        toad(a,32,40,1.0,3); warts(a,[(24,32,1.8),(40,33,1.5),(19,40,2),(45,40,2),(14,47,1.6),(50,46,1.6),(32,30,1.4)])
        drop(a,8,30,3,TE[1:]); drop(a,56,26,3.4,TE[1:]); drop(a,51,17,2,TE[1:])
    else:
        # trong dong sau lung (coc kien troi)
        DG=['#162c24','#264c3c','#3c7054','#62986c','#a4cc8c']
        a.part([ell(32,23,21,21)],DG,bias=.04)
        def ring(r,c):
            for q in range(96):
                t=q*math.pi/48; a.px(round(32+r*math.cos(t)-.5),round(23+r*math.sin(t)-.5),c)
        ring(18,DG[4]); ring(17,DG[0]); ring(12,DG[4])
        for q in range(16):
            t=q*math.pi/8; a.part([ell(32+14.6*math.cos(t),23+14.6*math.sin(t),1,1)],GD[2:],rim=False)
        for q in range(12):
            t=q*math.pi/6-math.pi/2
            a.poly([(int(32+11*math.cos(t)),int(23+11*math.sin(t))),(int(32+4*math.cos(t-.4)),int(23+4*math.sin(t-.4))),(int(32+4*math.cos(t+.4)),int(23+4*math.sin(t+.4)))],GD[2])
        toad(a,32,41,1.04,4); warts(a,[(23,33,2),(41,33,1.8),(17,41,2.2),(47,41,2.2),(12,48,1.7),(52,47,1.7),(28,29,1.3),(37,29,1.3)])
        a.part([cap(25,22,39,22,2.2)],GD[1:],bias=.2)
        for x,y in ((25,14),(32,11),(39,14)): a.part([cap(x,22,x,y,2.6,.4)],GD[1:],bias=.24)
        a.part([ell(32,20,2,2)],TE[2:],bias=.3)
        drop(a,6,40,3.2,TE[1:]); drop(a,58,34,3.6,TE[1:]); spark(a,[(6,12),(58,12)],'#74e2bc')
    return a
# ---- TE TE (Am + Tho)
def scaly(a,prims,flow,step=5,r=3.6):
    H=a.part(prims,TT,bias=.1)
    def f():
        pts=[]
        for j in range(-2,16):
            for i in range(-2,16):
                x=i*step+(j%2)*step/2; y=j*(step-1.4)
                pts.append((x,y))
        pts.sort(key=lambda p:-(p[0]*flow[0]+p[1]*flow[1]))
        for x,y in pts:
            if (int(x),int(y)) in H or (int(x+2),int(y+2)) in H:
                a.part([cap(x,y,x+flow[0]*r*.8,y+flow[1]*r*.8,r,.5)],TT[1:],bias=.16)
    clip(a,H,f)
    for (x,y) in H:
        if any((x+dx,y+dy) not in H for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))): a.px(x,y,TT[0])
    return H
def snout(a,hx,hy,s,er):
    a.part(bez([(hx+2,hy),(hx-4,hy),(hx-9*s,hy+2),(hx-15*s,hy+7*s)],7*s,2*s),CR[1:],bias=.14)
    a.part([ell(hx+3,hy-1,8.4*s,8*s)],CR[1:],bias=.22)
    a.part([ell(hx+7*s,hy-7*s,3*s,4*s,.4)],PK[1:],bias=.2)
    a.part(bez([(hx-5*s,hy-6*s),(hx+1,hy-11*s),(hx+9*s,hy-9*s),(hx+12*s,hy-2)],3*s,2*s),TT,bias=.16)
    a.part([ell(round(hx-15*s),round(hy+7*s),1.8,1.6)],BR[:3])
    eye(a,round(hx),round(hy-1),er); cheek(a,round(hx+2),round(hy+3*s))
def claw(a,x,y):
    for dx in (-3,-1,1): a.line((x+dx,y),(x+dx-1,y+2),CR[4])
def tete(k):
    a=Art(); ped2(a,PU[3],TN[3],[17,22,25][k])
    if k==0:
        scaly(a,[ell(36,41,14,13)],(.3,.95),5,3.4)
        scaly(a,bez([(46,46),(46,56),(30,56),(22,50)],5,2),(-.95,.2),4.4,3)
        a.part([ell(27,39,9.6,9.4)],CR[1:],bias=.22)
        a.part(bez([(19,34),(22,27),(33,27),(37,36)],2.8,2.6),TT,bias=.18)
        a.part([cap(22,42,16,47,3.6,1.8)],CR[1:],bias=.2); a.part([ell(16,47,1.8,1.6)],BR[:3])
        eye(a,24,37,3); eye(a,32,37,3); cheek(a,33,42); cheek(a,18,40)
        a.part([cap(29,48,27,52,2.4,2)],CR[1:],bias=.2); claw(a,27,53)
    elif k==1:
        scaly(a,bez([(42,38),(56,38),(62,50),(50,53)],7,2.4),(.75,.65),5,3.4)
        a.part([cap(40,44,43,53,4,3)],TT,bias=0); claw(a,43,54)
        scaly(a,[ell(35,37,15,11,-.08)],(.95,.35),6,4.4)
        for x,fx in ((43,45),(28,25)): a.part([cap(x,43,fx,52,4.6,3.2)],CR[1:],bias=.08); a.part([ell(fx,53,3.6,2.2)],CR[1:],bias=.2); claw(a,fx,54)
        scaly(a,[ell(43,42,6.6,7)],(.5,.85),4.4,3)
        snout(a,21,35,1.0,3)
    else:
        scaly(a,bez([(40,40),(58,30),(66,48),(46,53)],9,2.6),(.45,.9),5.6,4)
        for x,y in ((53,29),(59,36),(61,45)): a.part([cap(x-2,y+2,x+2,y-3,2.4,.3)],GD[1:],bias=.2)
        for x,fx in ((44,47),(32,30)): a.part([cap(x,42,fx,52,6,3.6)],TT,bias=.12); a.part([ell(fx-1,53,4.4,2.4)],CR[1:],bias=.2); claw(a,fx-1,54)
        scaly(a,[cap(38,41,29,24,12,9.6)],(.55,.84),6,4.4)
        a.part(bez([(25,26),(24,34),(28,44),(36,48)],4.6,3),CR[1:],bias=.1)
        for y in (31,36,41): a.line((22+(y-31)//3,y),(28+(y-31)//2,y),CR[0])
        snout(a,23,16,1.04,3)
        # binh thuoc phao co ngoi
        a.part([ell(14,39,8.4,8.4)],ST[:4],bias=.08); a.px(10,35,'#ffffff'); a.px(11,34,'#ffffff'); a.part([cap(11,39,17,39,1.4)],RD[2:],rim=False)
        a.part([cap(14,32,14,30,3,2.6)],OC,bias=.2)
        a.line((14,29),(11,26),OC[4]); a.line((11,26),(8,27),OC[4]); flame(a,7,27,8,4.4,-1)
        a.part(bez([(30,30),(26,40),(22,44),(17,45)],3.8,2.6),CR[1:],bias=.22); claw(a,17,46)
        spark(a,[(4,14),(59,16)])
    return a
# ---- DOI (Am + Moc)
def wing(a,d,sh,tip,pts):
    cx=32
    poly=[(cx+d*x,y) for x,y in [sh]+pts]
    old=dict(a.g)
    a.poly([(int(x),int(y)) for x,y in poly],DOI[2])
    for x,y in pts[1::2]: a.line((int(cx+d*(sh[0]+2)),int(sh[1]+3)),(int(cx+d*(x-1)),int(y-2)),DOI[3])
    for x,y in pts[1::2]: a.part([cap(cx+d*sh[0],sh[1]+1,cx+d*x,y,1.1,.5)],MS[:4],bias=.05,rim=False)
    for i in range(len(poly)):
        p,q=poly[i],poly[(i+1)%len(poly)]; a.line((int(p[0]),int(p[1])),(int(q[0]),int(q[1])),OUT)
    a.part(bez([(cx+d*sh[0],sh[1]),(cx+d*(sh[0]+8),tip[1]-4),(cx+d*(tip[0]-7),tip[1]-4),(cx+d*tip[0],tip[1])],2.4,1),MS[:4],bias=.18)
def bat_body(a,cy,s,er):
    for d in (-1,1):
        a.part([cap(32+d*6*s,cy-6*s,32+d*13*s,cy-19*s,5*s,.5)],DOI,bias=.2)
        a.part([cap(32+d*7*s,cy-8*s,32+d*11.6*s,cy-16*s,2.4*s,.4)],PK[1:],rim=False)
    a.part([ell(32,cy,12*s,11.6*s),cap(23,cy+3,41,cy+3,3*s)],DOI,bias=.26)
    a.part([ell(32,cy+6*s,7*s,4.6*s)],CR[1:],rim=False,bias=.14)
    for d in (-1,1): eye(a,round(32+d*5*s),round(cy-1),er); cheek(a,round(32+d*9*s-1),round(cy+4*s))
    a.part([ell(32,cy+4*s,1.8,1.3)],PK[1:],rim=False)
    y=round(cy+7*s); a.line((29,y),(35,y),OUT); a.px(29,y+1,'#ffffff'); a.px(35,y+1,'#ffffff')
def leafb(a,x,y,r,ang):
    a.part([cap(x,y,x+r*1.7*math.cos(ang),y+r*1.7*math.sin(ang),r*.75,.3)],MS[1:],bias=.28)
def doi(k):
    a=Art(); ped2(a,PU[3],MS[3],[17,21,25][k])
    def feet(y):
        for x in (28,36): a.part([cap(x,y,x,53,1.6)],DOI,bias=.2); a.line((x-2,54),(x+2,54),DOI[4])
    if k==0:
        for d in (-1,1): wing(a,d,(8,40),(20,33),[(20,33),(19,44),(15,42),(13,50),(8,47)])
        feet(48); bat_body(a,39,.9,3)
        leafb(a,32,30,3.6,-2.2); leafb(a,32,30,3.6,-.9)
    elif k==1:
        for d in (-1,1): wing(a,d,(8,34),(30,16),[(30,16),(30,35),(24,31),(22,42),(15,37),(11,46),(7,42)])
        feet(47); bat_body(a,37,.92,3)
        leafb(a,32,27,4,-2.3); leafb(a,32,27,4,-.8)
    else:
        for d in (-1,1): wing(a,d,(8,33),(29,9),[(29,9),(30,28),(25,23),(26,39),(19,34),(18,50),(12,43),(7,48)])
        feet(48); bat_body(a,37,1.0,4)
        a.part(bez([(22,46),(27,50),(37,50),(42,46)],1.8,1.8),MS[1:],bias=.2)
        for x,ang in ((24,2.6),(32,1.6),(40,.5)): leafb(a,x,49,3,ang)
        for x,y in ((25,24),(39,24)): leafb(a,x,y+2,4.4,-1.57+(x-32)*.09)
        a.part([ell(32,23,3.4,3.8)],TE[1:],bias=.34); a.px(31,21,'#ffffff')
        for x,y,r in ((5,48,2.8),(58,46,3.2),(53,53,2),(11,8,2.2),(54,40,1.6)): a.part([ell(x,y,r,r)],MS[2:],bias=.35); a.px(x-1,y-1,'#ffffff')
    return a
# ---- RAI CA (Thuy + Hoa)
def otter_head(a,hx,hy,s,er):
    for d in (-1,1): a.part([ell(hx+d*10*s,hy-6*s,3.6*s,3.6*s)],RC,bias=.22); a.part([ell(hx+d*10*s,hy-6*s,1.6*s,1.6*s)],PK[1:],rim=False)
    a.part([ell(hx,hy,12*s,9.6*s),cap(hx-9*s,hy+3*s,hx+9*s,hy+3*s,4*s)],RC,bias=.24)
    a.part([ell(hx,hy+4.6*s,8.4*s,4.8*s)],CR[1:],bias=.24,rim=False)
    for d in (-1,1):
        eye(a,round(hx+d*5.4*s),round(hy-1),er); cheek(a,round(hx+d*9*s-1),round(hy+3*s))
        for dy in (4,6): a.line((round(hx+d*7*s),round(hy+dy*s)),(round(hx+d*13*s),round(hy+(dy-.6)*s)),CR[4])
    a.part([ell(hx,hy+3*s,2.6,1.8)],BR[:3])
    y=round(hy+6.6*s); a.line((hx,y-2),(hx,y-1),OUT); a.line((hx-2,y),(hx,y-1),OUT); a.line((hx,y-1),(hx+2,y),OUT)
def stone(a,x,y,r):
    a.part([ell(x,y,r,r*.85)],FL[1:],bias=.14); a.line((int(x-r*.5),int(y)),(int(x+r*.1),int(y+r*.3)),FL[4]); a.line((int(x),int(y-r*.4)),(int(x+r*.5),int(y)),FL[4])
def raica(k):
    a=Art(); ped2(a,BL[3],RD[3],[17,22,25][k])
    if k==0:
        a.part(bez([(40,50),(52,52),(56,46),(52,40)],4,2),RC,bias=.14)
        a.part([ell(32,46,9,8.6)],RC,bias=.18); a.part([ell(32,47,5.4,6.4)],CR[1:],rim=False,bias=.18)
        for x in (26,38): a.part([ell(x,54,3.6,2.2)],RC,bias=.2)
        otter_head(a,32,32,.95,3)
        stone(a,32,45,4.6)
        for d in (-1,1): a.part([cap(32+d*8,43,32+d*4,46,2.4,2)],RC,bias=.34)
        puff(a,47,22,3.4)
    elif k==1:
        puff(a,10,22,4); puff(a,52,13,4.6)
        a.part(bez([(38,48),(54,56),(62,40),(52,30)],5,1.8),RC,bias=.14)
        a.part(bez([(32,34),(30,40),(34,46),(33,48)],7.4,9),RC,bias=.18); a.part(bez([(31,36),(30,41),(32,46),(32,49)],4,5.4),CR[1:],rim=False,bias=.18)
        for x in (24,42): a.part([cap(x,48,x+(x-33)*.2,53,4,3)],RC,bias=.16); a.part([ell(x+(x-33)*.3,54,4,2)],RC,bias=.24)
        otter_head(a,31,24,1.0,3)
        stone(a,18,34,4.8); a.part(bez([(26,40),(20,44),(16,42),(17,39)],3.2,2.6),RC,bias=.3)
        a.part(bez([(39,40),(44,40),(48,36),(48,32)],3.2,2.6),RC,bias=.3); drop(a,48,29,4.4,BL[1:])
    else:
        # vong nuoc va lua xoay quanh
        a.part(bez([(12,44),(-4,16),(18,0),(34,5)],3.6,.8),BL[1:],bias=.24)
        a.part(bez([(52,44),(68,16),(48,0),(32,6)],3.6,.8),FL[1:],bias=.22)
        puff(a,9,50,4.4); puff(a,55,50,4.4)
        a.part(bez([(38,48),(52,56),(60,44),(54,34)],5.4,2),RC,bias=.14)
        a.part(bez([(32,32),(29,39),(35,45),(33,48)],8,9.6),RC,bias=.18); a.part(bez([(31,34),(29,40),(33,45),(32,49)],4.4,5.8),CR[1:],rim=False,bias=.18)
        for x in (23,43): a.part([cap(x,47,x+(x-33)*.2,53,4.6,3.4)],RC,bias=.16); a.part([ell(x+(x-33)*.3,54,4.4,2.2)],RC,bias=.24)
        otter_head(a,32,22,1.08,4)
        a.part([cap(24,11,40,11,1.8)],GD[1:],bias=.2); a.part([ell(32,10,3,3.4)],BL[2:],bias=.3); a.px(31,8,'#ffffff')
        a.part(bez([(24,38),(16,40),(10,36),(11,30)],3.6,2.8),RC,bias=.3); stone(a,11,26,5.4); flame(a,11,23,8,4.6)
        a.part(bez([(41,38),(48,40),(54,36),(53,30)],3.6,2.8),RC,bias=.3); drop(a,53,29,5,BL[1:])
    return a
def sheet(ROWS,out):
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
    W=Image.new('RGB',(900,len(ROWS)*298+40),(34,27,20)); d=ImageDraw.Draw(W)
    for i,h in enumerate(['Dạng 1','Dạng 2','Dạng 3','Cỡ thật']): d.text(([130,400,670,848][i],20),h,font=f,fill=(243,232,210),anchor='mm')
    for r,(n,fn,key) in enumerate(ROWS):
        y=40+r*298; d.text((8,y+16),n,font=f,fill=(255,211,90),anchor='lm')
        d.rectangle((798,y+34,897,y+294),fill=(63,107,52))
        for k in range(3):
            art=fn(k); xs=[p[0] for p in art.g]; ys=[p[1] for p in art.g]
            if min(xs)<1 or min(ys)<1 or max(xs)>62: print('CLIP',key,k+1,min(xs),min(ys),max(xs))
            art.save(f'{key}{k+1}'); im=Image.open(f'{key}{k+1}.png').convert('RGBA'); x=k*264
            d.rectangle((x+3,y+34,x+263,y+294),fill=(63,107,52)); b=im.resize((256,256),0); W.paste(b,(x+5,y+36),b)
            s=im.resize((60,60),Image.LANCZOS); W.paste(s,(818,y+50+k*80),s)
    W.save(out)
R=[('Magic · Mèo mun (Ám + Hỏa)',meo,'meo'),('Poison · Cóc tía (Ám + Thủy)',coc,'coc'),('Gunpowder · Tê tê (Ám + Thổ)',tete,'tete'),('Disease · Dơi (Ám + Mộc)',doi,'doi'),('Vapor · Rái cá (Thủy + Hỏa)',raica,'raica')]
sheet(R,'dot 2.png')
for i in range(0,5,2): sheet(R[i:i+2],f'chk{i}.png')
