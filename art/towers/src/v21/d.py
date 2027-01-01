exec(open('d7.py').read().split("sheet([('Ice")[0])
d5=open('d5.py').read()
exec("def moctinh"+d5.split("def moctinh")[1].split("ITEMS=[")[0])
def ring(a,c1,c2,k): ped2(a,c1,c2,[18,22,25][k])
def feather(a,root,tip,r,col):
    x0,y0=root; x1,y1=tip; mx,my=(x0+x1)/2,(y0+y1)/2
    a.part(bez([root,(mx,my-2),(x1,y1+4),tip],r,.6),col,bias=.16)
def ph(k):
    if k==2: return phuong()
    a=Art(); ring(a,RD[3],MS[3],k)
    if k==0:   # phuong con moi no
        for d in (-1,1): feather(a,(32+d*8,42),(32+d*20,34),4.4,FL[1:])
        for t in ([(34,48),(44,52),(48,46),(47,40)],[(30,48),(20,52),(16,46),(17,41)]): a.part(bez(t,2.4,.8),GOLD[1:],bias=.16)
        a.part([ell(32,43,10,9),cap(28,45,28,52,3,1.6),cap(36,45,36,52,3,1.6)],FL[1:],bias=.2)
        a.part([ell(32,46,5.6,5)],GOLD[2:],rim=False,bias=.18)
        for x in (28,36): pl(a,[(x-3,54),(x+2,54)],GOLD[3]); pl(a,[(x,52),(x,54)],GOLD[3])
        a.part([ell(32,30,12,11)],FL[1:],bias=.28)
        for d,t in ((0,[(32,20),(31,12),(36,9),(40,13)]),(1,[(30,20),(25,16),(24,12),(27,10)])): a.part(bez(t,2,.6),GOLD[2:],bias=.25)
        for d in (-1,1): eye(a,32+d*6,30,3); cheek(a,32+d*9-1,35)
        B=[(29,34),(35,34),(32,39)]; P_(a,B,GD[3]); edge(a,B)
        spark(a,[(10,20),(54,22),(32,5)],'#ff8424')
    else:      # phuong to, duoi dang dai
        for p in ([(36,42),(50,50),(60,44),(58,32)],[(36,44),(46,56),(58,56),(62,48)]):
            a.part(bez(p,3.6,1.4),FL[:4],bias=.2); a.part(bez(p,1.2,.4),GOLD[2:],bias=.25)
            x,y=p[3]; a.part([ell(x,y,3,3.6)],GOLD[2:],bias=.2); a.part([ell(x,y,1.5,1.9)],MS[1:],bias=.3,rim=False)
        for tx,ty,r in ((55,12,4.4),(59,21,4),(49,6,4)): feather(a,(34,38),(tx,ty),r,FL[:4])
        a.part([ell(30,40,9.6,10),cap(27,44,26,52,3.6,1.6),cap(34,44,35,52,3.6,1.6),cap(28,36,24,28,5.4,4.6)],FL[:4],bias=.24)
        for x in (26,35): pl(a,[(x,51),(x,54)],GOLD[3]); pl(a,[(x-3,54),(x+2,54)],GOLD[3])
        a.part([ell(27,43,5,6)],GOLD[2:],bias=.14,rim=False)
        for tx,ty,r in ((52,20,3.6),(46,14,3.4),(54,28,3.2)): feather(a,(32,40),(tx,ty),r,GOLD[1:])
        for t in ([(25,18),(28,9),(36,8),(39,13)],[(27,20),(34,16),(38,18),(41,22)]): a.part(bez(t,2,.5),GOLD[2:],bias=.25)
        a.part([ell(22,24,8.4,8)],FL[:4],bias=.32)
        B=[(15,24),(7,27),(7,29),(16,29)]; P_(a,B,GD[3]); edge(a,B); eye(a,21,23,3); cheek(a,23,28)
        spark(a,[(6,52),(12,12),(44,4)],'#ff8424')
    return a
def mt(k):
    if k==2: return moctinh()
    a=Art(); ring(a,PU[3],MS[3],k)
    def face(cx,cy,mad):
        for d in (-1,1):
            if mad:
                a.part([ell(cx+d*5,cy,3.4,2.8,d*.35)],BK[:3],rim=False); a.part([ell(cx+d*5,cy+.4,1.8,1.6)],GD[2:],bias=.4,rim=False)
                pl(a,[(cx+d*9,cy-5),(cx+d*2,cy-2)],BARK[0])
            else: eye(a,cx+d*5,cy,3); cheek(a,cx+d*9-1,cy+4)
    if k==0:   # mam cay con
        for x,y,rot in ((22,19,.45),(42,19,-.45)):
            a.part([ell(x,y,8.4,4.4,rot)],MS[1:],bias=.14); pl(a,[(x-5,y-2 if x<32 else y+2),(x+5,y+2 if x<32 else y-2)],MS[3])
        a.part(bez([(32,30),(31,24),(33,22),(32,18)],1.8,1.4),MS[1:],bias=.2)
        a.part([ell(32,40,11,11.4),cap(27,46,22,54,5,2.2),cap(37,46,42,54,5,2.2),cap(23,40,16,45,3,1.4),cap(41,40,48,45,3,1.4)],BARK,bias=.2)
        face(32,39,False)
        pl(a,[(30,46),(32,47),(34,46)],BARK[0])
        for x,y0,y1 in ((27,30,34),(38,32,35),(33,49,52)): pl(a,[(x,y0),(x+1,y1)],BARK[1])
        a.part([cap(50,50,50,53,1.4)],CR[1:],bias=.3); a.part([ell(50,49,4,2.8)],PU[1:],bias=.3); a.px(49,48,'#ffffff')
        for x,y in ((9,28),(55,30)): a.part([ell(x,y,2,2)],MS[3:],bias=.4)
    else:      # cay non co tan
        for x,y,r in ((20,17,8.6),(44,17,8.6),(32,12,9.6),(14,26,5.4),(50,26,5.4)): a.part([ell(x,y,r,r*.82)],MS,bias=.04)
        for x,y in ((17,13),(28,7),(40,10),(48,19),(12,25),(34,16)): leafb(a,x,y,2.6,-2.2+(x%3)*.5)
        a.part([cap(32,26,32,44,8.6,8.4),cap(27,42,18,54,6,2),cap(37,42,46,54,6,2),cap(30,46,28,55,3.6,1.8),cap(35,46,39,55,3.6,1.8),
                *bez([(25,32),(16,30),(14,35),(12,42)],3.2,1.4),*bez([(39,32),(48,30),(50,35),(52,42)],3.2,1.4)],BARK,bias=.18)
        for d in (-1,1):
            for dx in (-2,1): pl(a,[(32+d*20,42),(32+d*20+dx,47)],BARK[1])
        face(32,32,True)
        a.poly([(27,39),(37,39),(35,43),(29,43)],BK[0])
        for x,y,d in ((28,39,1),(34,39,1),(31,42,-1)): a.poly([(x,y),(x+3,y),(x+1,y+3*d)],BARK[4])
        for x,y,s in ((17,46,.8),(47,44,.9)):
            a.part([cap(x,y,x,y+4*s,1.6*s)],CR[1:],bias=.3); a.part([ell(x,y,4.4*s,3*s)],PU[1:],bias=.3); a.px(x-1,y-1,'#ffffff')
        for x,y in ((6,36),(57,14)): a.part([ell(x,y,2,2)],MS[3:],bias=.4)
    return a
SK=['#1e3c28','#3a6a3c','#5c9450','#86bc68','#b8dc8c']
KS=['#28300c','#4c5a16','#74801e','#a4aa30','#d4d25c']
SH=['#5a2c04','#8a4e0a','#b8780e','#e4a81c','#ffd84a']
def sword(a,x0,y0,x1,y1):
    dx,dy=x1-x0,y1-y0; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; nx,ny=-uy,ux
    P=[(x0+nx*2.4,y0+ny*2.4),(x1-ux*5+nx*2.4,y1-uy*5+ny*2.4),(x1,y1),(x1-ux*5-nx*2.4,y1-uy*5-ny*2.4),(x0-nx*2.4,y0-ny*2.4)]
    P_(a,P,'#b8c4d8'); P_(a,[(x0+nx*2.2,y0+ny*2.2),(x1-ux*5+nx*2.2,y1-uy*5+ny*2.2),(x1,y1),(x0,y0)],'#f4f8ff'); edge(a,P)
    g=[(x0+nx*5,y0+ny*5),(x0+nx*5-ux*3,y0+ny*5-uy*3),(x0-nx*5-ux*3,y0-ny*5-uy*3),(x0-nx*5,y0-ny*5)]; P_(a,g,GD[3]); edge(a,g)
    a.part([cap(x0-ux*3,y0-uy*3,x0-ux*9,y0-uy*9,1.6)],RD[1:],bias=.2); a.part([ell(x0-ux*11,y0-uy*11,2,2)],GD[1:],bias=.3)
def shell(a,cx,cy,rx,ry):
    H=a.part([ell(cx,cy,rx,ry)],SH,bias=.06)
    def plates():
        w=rx*.34
        for ox,oy in ((0,-ry*.42),(-rx*.52,0),(rx*.52,0),(0,ry*.2),(-rx*.3,ry*.55),(rx*.4,ry*.55)):
            x,y=cx+ox,cy+oy; h=[(x-w,y),(x-w*.5,y-w*.7),(x+w*.5,y-w*.7),(x+w,y),(x+w*.5,y+w*.7),(x-w*.5,y+w*.7),(x-w,y)]
            pl(a,h,SH[1]); pl(a,[(x-w*.5,y-w*.7+1),(x+w*.5,y-w*.7+1)],SH[4])
    clip(a,H,plates)
    a.part(bez([(cx-rx,cy+ry*.35),(cx-rx*.4,cy+ry*1.02),(cx+rx*.4,cy+ry*1.02),(cx+rx,cy+ry*.35)],2.2,2.2),SH[2:],bias=.2)
def rq(k):
    a=Art(); ring(a,BL[3],GD[2],k)
    if k==0:   # rua con moi no, doi vo trung
        a.part([ell(38,42,12,10),cap(30,46,23,53,4.4,3),cap(45,46,50,53,4.4,3)],SK[1:],bias=.1)
        shell(a,39,40,13,11)
        a.part([ell(24,33,11,10.4),cap(24,36,32,44,7,6)],SK[1:],bias=.26)
        for d in (-1,1): eye(a,24+d*5,32,3); cheek(a,24+d*8-1,37)
        pl(a,[(21,38),(24,39),(27,38)],SK[0])
        E=[(15,25),(17,18),(23,15),(30,17),(33,24),(29,22),(26,26),(22,22),(19,26)]; P_(a,E,'#fff8e4'); edge(a,E); pl(a,[(19,21),(23,18),(28,19)],'#d8c8a0')
        for x,y in ((8,50),(56,28)): drop(a,x,y,2.4,BL[1:])
    elif k==1:
        a.part([ell(40,43,14,9),cap(29,44,22,53,5,3.4),cap(50,44,55,53,5,3.4),cap(40,45,38,53,4,3)],SK[1:],bias=.08)
        a.part(bez([(54,44),(59,45),(61,48),(62,47)],2.2,.6),SK[1:],bias=.1)
        shell(a,41,35,17,14)
        a.part([ell(18,28,10,9),*bez([(20,31),(20,40),(28,44),(34,44)],6.4,6)],SK[1:],bias=.24)
        for d in (-1,1): eye(a,18+d*4,26,3)
        pl(a,[(12,33),(18,35),(23,33)],SK[0]); a.part([ell(18,18,2.6,2.6)],GD[2:],bias=.3)
        cheek(a,9,31); cheek(a,25,31)
        for x,y,r in ((9,53,4),(55,57,3.4)): a.part([ell(x,y,r*1.4,r*.6)],BL[1:],bias=.14)
        for x,y in ((7,14),(56,16)): drop(a,x,y,2.4,BL[1:])
    else:      # Kim Quy: do so, ngam guom than
        a.part([ell(40,43,17,10),cap(27,42,16,52,8.4,5.8),cap(52,42,57,52,8.4,5.8),cap(40,46,40,53,6.4,5)],KS,bias=.0)
        for fx in (15,39,57):
            for d in (-3,0,3): a.px(fx+d,56,CR[4])
        a.part(bez([(56,42),(62,42),(64,48),(61,50)],2.8,.8),KS,bias=.1)
        shell(a,40,29,22,18)
        for x,y,r in ((25,14,3.6),(40,9,4.2),(55,14,3.6)):
            P=[(x-r,y+3),(x,y-r-1),(x+r,y+3)]; P_(a,P,SH[3]); edge(a,P); pl(a,[(x-r+1,y+2),(x,y-r)],SH[4])
        a.part([ell(18,29,11.4,10),*bez([(21,32),(20,43),(28,46),(36,45)],8.6,8)],KS,bias=.16)
        a.part([ell(16,34,8,4.6)],KS[2:],bias=.18,rim=False)
        for d in (-1,1): eye(a,18+d*5,26,3); pl(a,[(18+d*2,21),(18+d*9,19)],SK[0]); pl(a,[(18+d*2,20),(18+d*9,18)],SK[4])
        sword(a,12,37,40,38)
        pl(a,[(10,33),(16,35),(23,33)],SK[0])
        for p in ([(9,31),(2,33),(2,42),(6,45)],[(27,31),(34,29),(35,22),(31,20)]): a.part(bez(p,1.2,.4),GD[2:],bias=.24)
        for x,y,r in ((8,55,4),(29,58,3.6),(50,57,4.4)):
            a.part([ell(x,y,r*1.4,r*.55)],BL[1:],bias=.14); pl(a,[(x-r,y-1),(x,y-2),(x+r,y-1)],'#ffffff')
        for x,y in ((6,10),(60,28)): spark(a,[(x,y)],'#ffd040')
    return a
sheet([('Flame · Phượng lửa (Hỏa + Mộc)',ph,'ph'),('Mushroom · Mộc Tinh (Thổ + Mộc)',mt,'mt'),('Hydro · Rùa Kim Quy (Thủy + Thổ)',rq,'rq')],'../v21/dot cuoi.png')
