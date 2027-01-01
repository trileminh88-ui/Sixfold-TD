exec(open('d2.py').read().split("R=[('Magic")[0])
SK=['#5a2c24','#8c5040','#bc7c5c','#e4a880','#fcd4ac']
PG=['#241008','#4c2410','#7c3e18','#ac6224','#dc9440','#f8c470']
def plate(a,x,y,ang,r):
    ux,uy=math.cos(ang),math.sin(ang); nx,ny=-uy,ux
    P=[(x+nx*r,y+ny*r),(x+ux*r*.9+nx*r*.7,y+uy*r*.9+ny*r*.7),(x+ux*r*1.8,y+uy*r*1.8),(x+ux*r*.9-nx*r*.7,y+uy*r*.9-ny*r*.7),(x-nx*r,y-ny*r),(x-ux*r*.6,y-uy*r*.6)]
    P=[(int(round(p)),int(round(q))) for p,q in P]
    a.poly(P,PG[3])
    a.poly([P[5],P[0],P[1],P[2]] if ny<0 else [P[5],P[4],P[3],P[2]],PG[4])
    for i in range(5): a.line(P[i],P[i+1],PG[0]) if i<4 else None
    a.line((int(x),int(y)),(int(round(x+ux*r)),int(round(y+uy*r))),PG[5])
def armour(a,prims,ang,r=3.8):
    H=a.part(prims,PG[1:],bias=.06)
    def f():
        ux,uy=math.cos(ang),math.sin(ang); nx,ny=-uy,ux
        cells=[(i*r*1.55+(j%2)*r*.78, j*r*1.5) for j in range(-16,17) for i in range(-16,17)]
        cells=[(ux*i+nx*j+32, uy*i+ny*j+32) for i,j in ((c[1],c[0]) for c in cells)]
        cells.sort(key=lambda p:-(p[0]*ux+p[1]*uy))
        for x,y in cells:
            if any((int(x+ux*k),int(y+uy*k)) in H for k in (0,r,r*1.5)): plate(a,x,y,ang,r)
    clip(a,H,f)
    for (x,y) in H:
        if any((x+dx,y+dy) not in H for dx,dy in ((1,0),(-1,0),(0,1),(0,-1))): a.px(x,y,PG[0])
def tail_scaly(a,p,r0,r1):
    a.part(bez(p,r0,r1),PG[1:],bias=.08)
    def at(t):
        u=1-t; return tuple(u**3*p[0][k]+3*u*u*t*p[1][k]+3*u*t*t*p[2][k]+t**3*p[3][k] for k in (0,1))
    for i in range(9,0,-1):
        t=i/10.0; x,y=at(t); x2,y2=at(t+.05); ang=math.atan2(y2-y,x2-x); r=r0+(r1-r0)*t
        plate(a,x,y,ang,max(2,r*.62))
def pg_head(a,hx,hy,s,er):
    a.part([ell(hx+5*s,hy-6*s,2.6*s,4*s,.5)],SK,bias=.14)
    a.part(bez([(hx+2,hy+1),(hx-4,hy+1),(hx-9*s,hy+3),(hx-14*s,hy+7*s)],6*s,1.8*s),SK[1:],bias=.24)
    a.part([ell(hx+2,hy,8*s,7.6*s)],SK[1:],bias=.26)
    for x,y,rr in [(hx+8,hy-1,3.2),(hx+5,hy-6,3.4),(hx-1,hy-7,3.2),(hx-6,hy-4,2.6)]: plate(a,hx+(x-hx)*s,hy+(y-hy)*s,.25 if x>hx else -.05,rr*s)
    a.part([ell(round(hx-14*s),round(hy+7*s),1.9,1.7)],BR[:3])
    eye(a,round(hx-1),round(hy),er); cheek(a,round(hx+2),round(hy+4*s))
    a.line((round(hx-11*s),round(hy+8*s)),(round(hx-5*s),round(hy+7*s)),PG[1])
def paw(a,x,y=54,big=1):
    a.part([ell(x,y,3.8*big,2.2)],SK[1:],bias=.24)
    for dx in (-3,-1,1): a.line((int(x+dx),y),(int(x+dx-1),y+2),CR[4])
def phao(a,x,y):   # banh phao do
    a.line((x+1,y-2),(x+1,y+17),GD[2])
    for i in range(4):
        for d in (-1,1):
            yy=y+i*4+(2 if d>0 else 0); a.part([cap(x+1,yy,x+1+d*5,yy+2.4,2,2)],RD[1:],bias=.24); a.px(x+1+d*6,yy+3,GD[3])
    a.part([ell(x+1,y-3,2.8,2.4)],GD[2:],bias=.3)
def tete(k):
    a=Art(); ped2(a,PU[3],TN[3],[17,22,25][k])
    if k==0:
        armour(a,[ell(35,41,15,13.6)],1.15,4.2)
        tail_scaly(a,[(48,44),(54,58),(30,58),(18,50)],6,2.6)
        pg_head(a,25,39,.92,3); eye(a,32,39,3)
        paw(a,29,49,.8)
    elif k==1:
        tail_scaly(a,[(44,36),(58,30),(63,54),(46,54)],8.4,2.6)
        a.part([cap(43,42,46,52,4.4,3)],SK,bias=.08); paw(a,46)
        a.part([cap(29,42,32,52,4,2.8)],SK,bias=.06); paw(a,32)
        armour(a,[ell(35,36,15.4,11.6,-.06),ell(30,38,11,10)],.22,4.4)
        a.part([cap(40,43,36,52,5,3.2)],PG[1:],bias=.16); paw(a,35)
        a.part([cap(25,43,20,52,4.6,3)],PG[1:],bias=.18); paw(a,19)
        pg_head(a,20,33,1.0,3)
    else:
        tail_scaly(a,[(39,49),(64,50),(63,4),(42,8)],9,2.4)
        for x,y in ((55,30),(54,20),(48,11)): a.part([cap(x-1,y+1,x+4,y-3,2.2,.3)],GD[1:],bias=.24)
        for x,fx,b in ((42,44,0),(31,28,1)):
            a.part([cap(x,42,fx+2,50,6.2,3.8),cap(fx+2,50,fx,52,3.8,3)],PG[1:],bias=.12); paw(a,fx,54,1.2)
        armour(a,[cap(38,41,30,25,11.6,9)],1.05,4.4)
        a.part(bez([(25,25),(23,33),(27,43),(35,47)],4.8,3.2),SK[1:],bias=.2)
        for y in (31,36,41): a.line((22+(y-31)//3,y),(28+(y-31)//2,y),SK[1])
        pg_head(a,24,16,1.06,3)
        a.part(bez([(34,28),(30,36),(22,38),(14,33)],4,2.8),PG[1:],bias=.26); paw(a,13,32)
        phao(a,10,35)
        flame(a,11,31,7,4.4,-1); spark(a,[(4,20),(3,47),(58,50)])
    return a
# ---- DOI
BAT=['#12061f','#241038','#3a1e5a','#56327e','#7c54a8','#b490dc']
def bat_face(a,hx,hy,s,er,flip=False):
    v=-1 if flip else 1
    for d in (-1,1):
        a.part([cap(hx+d*6*s,hy-v*5*s,hx+d*12.4*s,hy-v*15*s,4.6*s,.5)],BAT[1:],bias=.24)
        a.part([cap(hx+d*7*s,hy-v*7*s,hx+d*11*s,hy-v*13*s,2.2*s,.4)],PK[1:],rim=False)
    a.part([ell(hx,hy,10.6*s,9.8*s)],BAT[1:],bias=.28)
    a.part([ell(hx,hy+v*4.4*s,5.4*s,3.6*s)],BAT[3:],bias=.24,rim=False)
    for d in (-1,1): eye(a,round(hx+d*4.6*s),round(hy-v*1),er); cheek(a,round(hx+d*8*s-1),round(hy+v*3*s))
    a.part([ell(hx,hy+v*3*s,1.7,1.3)],PK[2:],rim=False)
    y=round(hy+v*6*s); a.line((hx-3,y),(hx+3,y),OUT)
    for x in (hx-2,hx+2): a.px(x,y+v,'#ffffff'); a.px(x,y+v*2,'#ffffff') if s>=1 else None
def membrane(a,cx,d,pts,bones,root):
    P=[(int(cx+d*x),int(y)) for x,y in pts]
    a.poly(P,BAT[2])
    for x,y in bones: a.line((int(cx+d*(root[0]+2)),int(root[1]+3)),(int(cx+d*(x-2)),int(y-2)),BAT[3])
    for i in range(len(P)): a.line(P[i],P[(i+1)%len(P)],OUT)
    for x,y in bones: a.part([cap(cx+d*root[0],root[1],cx+d*x,y,1.2,.6)],BAT[3:],bias=.1,rim=False)
def spores(a,pts):
    for x,y,r in pts: a.part([ell(x,y,r,r)],MS[2:],bias=.35); a.px(int(x-1),int(y-1),'#ffffff')
def doi(k):
    a=Art(); ped2(a,PU[3],MS[3],[17,21,25][k])
    if k==0:   # cuon canh ngu
        a.part([ell(32,43,13,12.4)],BAT[1:],bias=.14)
        bat_face(a,32,35,.96,3)
        for d in (-1,1):
            a.part(bez([(32+d*13,34),(32+d*16,50),(32+d*6,55),(32-d*3,48)],5.4,3),BAT[:4],bias=.16)
            a.line((32+d*12,38),(32+d*6,50),MS[3]); a.line((32+d*15,42),(32+d*11,51),MS[2])
            a.part([cap(32+d*13,34,32+d*16,30,1.4,.6)],MS[1:],bias=.3)
        for x in (28,36): a.line((x-2,55),(x+2,55),BAT[5])
        leafb(a,32,26,3.8,-2.2); leafb(a,32,26,3.8,-.9)
    elif k==1:   # dang bay
        for d in (-1,1):
            membrane(a,32,d,[(5,30),(15,16),(30,12),(29,28),(24,26),(22,38),(16,33),(11,41),(5,37)],[(29,28),(22,38),(11,41)],(5,29))
            a.part(bez([(32+d*5,30),(32+d*12,16),(32+d*20,11),(32+d*30,12)],2.4,.9),MS[:4],bias=.2)
        a.part([ell(32,37,7.6,9)],BAT[1:],bias=.24); a.part([ell(32,39,4,5.4)],BAT[3:],rim=False,bias=.2)
        for x in (29,35): a.part([cap(x,43,x,48,1.4)],BAT[2:],bias=.2); a.line((x-1,49),(x+1,49),BAT[5])
        bat_face(a,32,26,.94,3)
        leafb(a,32,17,4,-2.2); leafb(a,32,17,4,-.9)
        a.part([ell(32,55.5,9,1.8)],ST[:2],rim=False); spores(a,[(8,50,2),(55,49,2.4)])
    else:   # treo nguoc tren canh day leo
        for d in (-1,1):
            a.part(bez([(32+d*25,54),(32+d*28,26),(32+d*21,6),(32,6)],3.6,2.6),BR[1:],bias=.12)
            for x,y,ang in ((25,40,-.3),(24,24,-.9),(16,9,-1.9)):
                leafb(a,32+d*x,y,3.4,ang if d>0 else math.pi-ang)
        for d in (-1,1):
            membrane(a,32,d,[(4,23),(14,19),(25,22),(27,48),(21,41),(18,52),(12,43),(7,48),(4,40)],[(27,48),(18,52),(7,48)],(4,25))
            a.part(bez([(32+d*4,23),(32+d*12,16),(32+d*20,18),(32+d*25,22)],2.2,.9),MS[:4],bias=.2)
        a.part([ell(32,23,8,10)],BAT[1:],bias=.24); a.part([ell(32,25,4.4,6)],BAT[3:],rim=False,bias=.2)
        for d in (-1,1): a.part([cap(32+d*3,14,32+d*4,8,1.8,1.2)],BAT[2:],bias=.24); a.line((32+d*4-2,6),(32+d*4+2,6),BAT[5])
        bat_face(a,32,38,1.06,4,True)
        a.part(bez([(24,29),(28,33),(36,33),(40,29)],1.8,1.8),MS[1:],bias=.24); a.part([ell(32,31,2.6,2.6)],TE[1:],bias=.34)
        spores(a,[(9,52,3),(55,52,2.6),(45,56,1.6),(19,57,1.6),(11,13,2),(53,14,2.4)])
    return a
R=[('Gunpowder · Tê tê (Ám + Thổ)',tete,'tete'),('Disease · Dơi (Ám + Mộc)',doi,'doi')]
sheet(R,'te te va doi.png')
