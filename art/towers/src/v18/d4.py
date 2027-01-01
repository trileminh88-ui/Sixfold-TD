exec(open('d3.py').read().split("R=[('Gunpowder")[0])
def R_(x,y,c,t):
    dx,dy=x-c[0],y-c[1]; return (c[0]+dx*math.cos(t)-dy*math.sin(t), c[1]+dx*math.sin(t)+dy*math.cos(t))
def rp(p,c,t):
    if p[0]=='c': return cap(*R_(p[1],p[2],c,t),*R_(p[3],p[4],c,t),p[5],p[6])
    return ell(*R_(p[1],p[2],c,t),p[3],p[4],p[5]+t)
def doi(k):
    a=Art(); ped2(a,PU[3],MS[3],[17,22,25][k])
    if k==0:   # treo nguoc
        a.part(bez([(49,55),(58,28),(52,8),(26,11)],3.4,2.4),BR[1:],bias=.12)
        for x,y,ang in ((54,30,-.3),(50,14,-1.0),(26,11,3.3),(54,45,.2)): leafb(a,x,y,3.4,ang)
        for x in (28,34): a.part([cap(x,17,x,12,1.5,1.2)],BAT[2:],bias=.24); a.line((x-2,10),(x+2,10),BAT[5])
        a.part([ell(31,26,9,11.4)],BAT[1:],bias=.16)
        for d in (-1,1):
            a.part(bez([(31+d*6,18),(31+d*14,26),(31+d*11,36),(31+d*3,34)],3.4,2),BAT[:4],bias=.18)
            a.line((31+d*7,20),(31+d*9,32),MS[3])
        bat_face(a,31,39,.9,3,True)
    elif k==1:   # bay nghieng
        c,t=(32,29),-.38
        for d,sh in ((-1,0),(1,0)):
            pts=[(5,30),(15,16),(28,13),(27,29),(23,27),(21,38),(16,33),(11,41),(5,37)]
            P=[R_(32+d*x,y,c,t) for x,y in pts]; P=[(int(round(x)),int(round(y))) for x,y in P]
            a.poly(P,BAT[2])
            for i in range(len(P)): a.line(P[i],P[(i+1)%len(P)],OUT)
            for x,y in ((28,29),(21,38),(11,41)):
                a.part([rp(cap(32+d*5,29,32+d*x,y,1.2,.6),c,t)],BAT[3:],bias=.1,rim=False)
            a.part([rp(p,c,t) for p in bez([(32+d*5,30),(32+d*12,16),(32+d*20,11),(32+d*29,13)],2.4,.9)],MS[:4],bias=.2)
        a.part([rp(ell(32,37,7.6,9),c,t)],BAT[1:],bias=.24); a.part([rp(ell(32,39,4,5.4),c,t)],BAT[3:],rim=False,bias=.2)
        for x in (29,35): a.part([rp(cap(x,43,x,49,1.4,1.4),c,t)],BAT[2:],bias=.2)
        hx,hy=[int(round(v)) for v in R_(32,26,c,t)]
        bat_face(a,hx,hy,.94,3)
        for ang in (-2.2,-.9):
            lx,ly=R_(32,17,c,t); leafb(a,lx,ly,4,ang+t)
        a.part([ell(32,55.5,9,1.8)],ST[:2],rim=False)
        for x,y in ((53,20),(56,27),(52,34)): a.line((x,y),(x+7,y-3),'#cfe8b8')   # vet gio
        spores(a,[(10,50,2),(52,50,2.4)])
    else:   # xoe canh
        for d in (-1,1):
            pts=[(5,28),(13,14),(23,5),(29,4),(30,22),(29,45),(24,37),(21,50),(14,41),(9,50),(5,40)]
            membrane(a,32,d,pts,[(31,22),(29,45),(21,50),(9,50)],(5,29))
            a.part(bez([(32+d*5,28),(32+d*12,10),(32+d*22,3),(32+d*29,5)],3,1),MS[:4],bias=.2)
            a.part([cap(32+d*23,5,32+d*21,1.5,1.4,.4)],CR[1:],bias=.3)
            for x,y in ((31,22),(29,45)): leafb(a,32+d*x,y,2.6,1.57-d*.9)
        for x in (28,36): a.part([cap(x,44,x,53,2.2,1.6)],BAT[1:],bias=.2); a.line((x-2,54),(x+2,54),BAT[5])
        a.part([ell(32,38,9,11)],BAT[1:],bias=.24); a.part([ell(32,41,5,7)],BAT[3:],rim=False,bias=.2)
        bat_face(a,32,24,1.08,4)
        a.part(bez([(23,33),(28,38),(36,38),(41,33)],1.8,1.8),MS[1:],bias=.24); a.part([ell(32,37,3,3)],TE[1:],bias=.34)
        a.part([ell(32,13,2.4,3)],MS[2:],bias=.34); a.px(31,12,'#ffffff')
        spores(a,[(8,55,2.6),(56,55,2.6),(17,57,1.4),(47,57,1.4)])
    return a
R=[('Disease · Dơi (Ám + Mộc)',doi,'doi')]
sheet(R,'doi.png')
