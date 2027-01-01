exec(open('../v21/d.py').read().split("sheet([('Flame")[0])
s=open('../v21/d.py').read()
d5=open('d5.py').read()
def wface(a,cx,cy,old):
    if not old:     # dang 2: mat to, may la, mieng cuoi ranh manh
        for d in (-1,1):
            x=cx+d*5
            eye(a,x,cy,3)
            a.part(bez([(cx+d*2,cy-4),(cx+d*5,cy-8),(cx+d*8,cy-8),(cx+d*10,cy-6)],1.6,.5),MS[1:],bias=.3)
            cheek(a,int(cx+d*9-1),int(cy+4))
        P_(a,[(cx-5,cy+6),(cx+5,cy+6),(cx+2,cy+10),(cx-2,cy+10)],BARK[0])
        P_(a,[(cx-3,cy+6),(cx-1,cy+6),(cx-2,cy+8)],'#fff8e4'); P_(a,[(cx+1,cy+6),(cx+3,cy+6),(cx+2,cy+8)],'#fff8e4')
    else:           # dang 3: hoc mat sau ruc sang, mieng hoc cay nanh go
        for d in (-1,1):
            S_=[(cx+d*1,cy+1),(cx+d*3,cy-2),(cx+d*11,cy-5),(cx+d*10,cy+1),(cx+d*6,cy+4),(cx+d*2,cy+3)]
            P_(a,S_,BARK[0])
            E=[(cx+d*3,cy),(cx+d*9,cy-3),(cx+d*8,cy+1),(cx+d*5,cy+2)]; P_(a,E,GD[3]); a.px(cx+d*6,cy,'#fffbe0'); a.px(cx+d*5,cy,'#fffbe0')
            a.part(bez([(cx+d*1,cy-2),(cx+d*4,cy-3),(cx+d*8,cy-7),(cx+d*14,cy-8)],2.4,.8),BARK[:4],bias=.26)
        M=[(cx-9,cy+8),(cx-4,cy+7),(cx,cy+9),(cx+4,cy+7),(cx+9,cy+8),(cx+6,cy+15),(cx,cy+17),(cx-6,cy+15)]
        P_(a,M,BARK[0])
        for x,y,h in ((-7,8,4),(-2,8,3),(2,8,3),(6,8,4),(-5,15,-4),(3,15,-4),(-1,16,-3)):
            P_(a,[(cx+x-1,cy+y),(cx+x+2,cy+y),(cx+x,cy+y+h)],BARK[4])
        for d in (-1,1):
            for ox,oy,r in ((10,7,2.6),(11,11,2.4),(9,15,2),(8,19,1.6)):
                a.part([ell(cx+d*ox,cy+oy,r,r*.9)],MS[1:],bias=.22)
def mt(k):
    if k==0: return mt0(0)
    a=Art(); ring(a,PU[3],MS[3],k)
    if k==1:
        for x,y,r in ((20,17,8.6),(44,17,8.6),(32,12,9.6),(14,26,5.4),(50,26,5.4)): a.part([ell(x,y,r,r*.82)],MS,bias=.04)
        for x,y in ((17,13),(28,7),(40,10),(48,19),(12,25),(34,16)): leafb(a,x,y,2.6,-2.2+(x%3)*.5)
        a.part([cap(32,26,32,44,9.4,9),cap(27,42,18,54,6,2),cap(37,42,46,54,6,2),cap(30,46,28,55,3.6,1.8),cap(35,46,39,55,3.6,1.8),
                *bez([(25,34),(16,32),(14,37),(12,43)],3.2,1.4),*bez([(39,34),(48,32),(50,37),(52,43)],3.2,1.4)],BARK,bias=.18)
        for d in (-1,1):
            for dx in (-2,1): pl(a,[(32+d*20,43),(32+d*20+dx,48)],BARK[1])
        wface(a,32,31,False)
        for x,y,s in ((16,47,.8),(48,45,.9)):
            a.part([cap(x,y,x,y+4*s,1.6*s)],CR[1:],bias=.3); a.part([ell(x,y,4.4*s,3*s)],PU[1:],bias=.3); a.px(x-1,y-1,'#ffffff')
        for x,y in ((6,36),(57,14)): a.part([ell(x,y,2,2)],MS[3:],bias=.4)
    else:
        for x,y,r in ((15,15,9),(49,15,9),(32,9,10),(24,14,8),(41,13,8),(9,25,6),(55,25,6)): a.part([ell(x,y,r,r*.82)],MS,bias=.04)
        for x,y in ((11,12),(20,8),(30,4),(40,8),(52,11),(17,19),(47,19),(8,24),(56,23),(33,11)): leafb(a,x,y,2.8,-2.2+(x%3)*.5)
        a.part([cap(32,24,32,42,12.4,12),
                *bez([(27,42),(20,50),(12,50),(7,55)],5.4,1),*bez([(37,42),(44,50),(52,50),(57,55)],5.4,1),*bez([(30,44),(30,52),(24,54),(21,58)],4.4,1),*bez([(34,44),(36,52),(42,54),(44,58)],4.4,1),
                *bez([(23,32),(14,30),(10,34),(8,42)],3.8,1.8),*bez([(41,32),(50,30),(54,34),(56,42)],3.8,1.8)],BARK,bias=.18)
        for d in (-1,1):
            for dx in (-3,0,3): pl(a,[(32+d*24,42),(32+d*24+dx,48)],BARK[1])
            a.part(bez([(32+d*5,18),(32+d*9,10),(32+d*14,12),(32+d*17,5)],2.4,.6),BARK,bias=.2)
        wface(a,32,27,True)
        for x,y,s in ((16,45,1),(49,45,.9)):
            a.part([cap(x,y,x,y+4*s,1.6*s)],CR[1:],bias=.3); a.part([ell(x,y,4.4*s,3*s)],PU[1:],bias=.3); a.px(x-1,y-1,'#ffffff')
        for x,y in ((5,40),(58,36),(54,6)): a.part([ell(x,y,2,2)],MS[3:],bias=.4)
    return a
src="def mt0"+s.split("def mt")[1].split("SK=[")[0].replace("if k==2: return moctinh()","pass")
exec(src)
# ---- rua dang 1-2: dung nghieng, co vuon tu duoi mai
def turtle(a,k):
    big=k==1
    cx,cy,rx,ry=(39,37,16,13) if big else (38,40,13,11)
    legs=((27,24),(47,49)) if big else ((29,27),(45,47))
    far=((34,33),(54,56)) if big else ((35,34),(50,52))
    for x,fx in far: a.part([cap(x,cy+5,fx,51,3.6,3)],SK[1:4],bias=-.04)
    a.part(bez([(cx+rx-2,cy+6),(cx+rx+4,cy+7),(cx+rx+6,cy+10),(cx+rx+8,cy+8)],2,.5),SK[1:],bias=.1)
    for x,fx in legs:
        a.part([cap(x,cy+6,fx,52,4.8 if big else 4.2,3.6 if big else 3.2),ell(fx-1,53.6,4.6 if big else 4,2.6)],SK[1:],bias=.14)
        for dd in (-3,0,2): a.px(fx+dd-1,55,CR[3])
    a.part([ell(cx,cy+7,rx-2,5)],SK[2:],bias=.1)                       # yem
    hx,hy=(16,24) if big else (19,29)
    a.part(bez([(cx-rx+6,cy+5),(cx-rx-3,cy+5),(hx+2,hy+12),(hx+2,hy+4)],5.4 if big else 4.8,4.4 if big else 4),SK[1:],bias=.18)
    for i in range(2):
        pl(a,[(hx-1+i,hy+11+i*3),(hx+5+i,hy+12+i*3)],SK[2])
    shell(a,cx,cy,rx,ry)
    a.part([ell(hx,hy,10 if big else 10.6,9 if big else 10)],SK[1:],bias=.28)
    for d in (-1,1):
        eye(a,hx+d*4,hy-1,3); cheek(a,hx+d*8-1,hy+3)
    pl(a,[(hx-3,hy+5),(hx,hy+6),(hx+3,hy+5)],SK[0])
    return hx,hy
def rq_new(k):
    if k==2: return rq(2)
    a=Art(); ring(a,BL[3],GD[2],k); hx,hy=turtle(a,k)
    if k==0:
        E=[(hx-9,hy-6),(hx-7,hy-12),(hx-1,hy-15),(hx+6,hy-13),(hx+9,hy-7),(hx+5,hy-8),(hx+2,hy-5),(hx-2,hy-8),(hx-5,hy-5)]
        P_(a,E,'#fff8e4'); edge(a,E); pl(a,[(hx-5,hy-10),(hx-1,hy-12),(hx+4,hy-11)],'#d8c8a0')
        for x,y in ((6,50),(57,28)): drop(a,x,y,2.4,BL[1:])
    else:
        a.part([ell(hx,hy-10,2.6,2.6)],GD[2:],bias=.3)
        for x,y in ((6,55),(58,57)): a.part([ell(x,y,5,2)],BL[1:],bias=.14)
        for x,y in ((5,14),(56,16)): drop(a,x,y,2.4,BL[1:])
    return a
sheet([('Mushroom · Mộc Tinh (Thổ + Mộc)',mt,'mt'),('Hydro · Rùa Kim Quy (Thủy + Thổ)',rq_new,'rq')],'../v21/moc tinh va rua.png')
