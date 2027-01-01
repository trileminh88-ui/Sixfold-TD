exec(open('d7.py').read().split("sheet([('Ice")[0])
def vanganh3():
    a=Art(); ped2(a,GD[3],MS[3],24)
    def flower(x,y,r=2.6):
        for i in range(5):
            t=i*2*math.pi/5-1.57; a.part([ell(x+r*1.15*math.cos(t),y+r*1.15*math.sin(t),r*.8,r*.8)],PK[2:],bias=.3,rim=False)
        a.part([ell(x,y,r*.6,r*.6)],GD[3:],bias=.3,rim=False)
    # duoi dai
    for d in (-1,1):
        t=[(32,46),(32+d*6,56),(32+d*18,58),(32+d*22,50)]
        a.part(bez(t,3.2,1),BK[1:],bias=.22); a.part(bez(t,1.4,.4),GOLD[2:],bias=.25,rim=False)
    # canh xoe: long vang, dau long den
    for d in (-1,1):
        tips=[(29,9),(29,18),(28,26),(24,33),(18,38)]
        for i,(x,y) in enumerate(tips):
            P=[(32+d*8,30+i),(32+d*(x-7),y-3+i*.5),(32+d*x,y),(32+d*(x-5),y+5),(32+d*8,38)]
            P_(a,P,BK[2]); edge(a,P)
            Q=[(32+d*8,31+i),(32+d*(x-9),y-1+i*.5),(32+d*(x-6),y+1),(32+d*(x-8),y+4),(32+d*8,37)]
            P_(a,Q,GOLD[3] if i%2==0 else GOLD[2]); pl(a,[(32+d*9,31+i),(32+d*(x-9),y-1+i*.5)],GOLD[4])
        a.part(bez([(32+d*6,33),(32+d*12,22),(32+d*18,18),(32+d*23,14)],3.8,1.4),GOLD,bias=.24)
    for x in (28,36): a.part([cap(x,46,x,53,1.5)],BR[1:]); pl(a,[(x-3,54),(x+2,54)],BR[3])
    a.part([ell(32,39,9,10.4)],GOLD,bias=.22); a.part([ell(32,42,5,6)],GOLD[2:],bias=.34,rim=False)
    for y in (39,43): pl(a,[(29,y),(30,y+1),(32,y),(34,y+1),(35,y)],GOLD[1])
    a.part([ell(32,23,10,9.4)],GOLD,bias=.3)
    for d in (-1,1):
        m=[(32+d*2,23),(32+d*6,20),(32+d*11,18),(32+d*11,22),(32+d*4,26)]; P_(a,m,BK[1])
        eye(a,32+d*5,23,3); cheek(a,32+d*8-1,28)
    B=[(29,26),(35,26),(32,32)]; P_(a,B,RD[2]); edge(a,B); pl(a,[(30,27),(34,27)],RD[3])
    for t in ([(32,14),(30,8),(33,6),(38,7)],[(31,14),(25,11),(25,8),(27,6)]): a.part(bez(t,1.8,.5),GOLD,bias=.3)
    flower(11,49,3); flower(53,49,3); flower(11,7,2.8); flower(53,7,2.8)
    for x,y,ang in ((6,52,2.9),(58,52,.25),(15,5,.5),(49,5,2.6)): leafb(a,x,y,2.6,ang)
    return a
def va3(k): return vanganh3() if k==2 else va(k)
sheet([('Ice · Bạch Trĩ (Quang + Thủy)',bt,'bt'),('Life · Vàng Anh (Quang + Mộc)',va3,'va')],'bach tri va vang anh.png')
