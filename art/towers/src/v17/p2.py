s=open('five.py').read()
# sua loi cat mat cot khi vay quat manh
i=s.index('def pose'); j=s.index('def mask')
s=s[:i]+'''def pose(im,cut,dy,w,x0,side):
    out=Image.new('RGBA',(72,88))
    out.alpha_composite(im.crop((0,cut,64,64)),(4,cut+16))
    for x in range(64):
        d=x-32; k=max(0,abs(d)-x0)/max(1,32-x0) if (side==0 or d*side>0) else 0
        s=dy+round(w*k)
        if s<0:
            fill=im.crop((x,cut-1,x+1,cut))
            for g in range(cut+s,cut): out.alpha_composite(fill,(x+4,g+16))
        out.alpha_composite(im.crop((x,0,x+1,cut)),(x+4,16+s))
    return out
'''+s[j:]
s=s.replace("top=ov.crop((0,0,72,cut+4+min(0,0))); bot=ov.crop((0,cut+4,72,72))","top=ov.crop((0,0,72,cut+16)); bot=ov.crop((0,cut+16,72,88))").replace("s.alpha_composite(top,(ox-4+dx,oy-4))","full=Image.new('RGBA',(W_,H_+32)); full.alpha_composite(top,(ox-4+dx,oy)); s.alpha_composite(full.crop((0,16,W_,16+H_)))")
# lua ba lop
s=s.replace('''def fx_fire(s,k,t,m0,tg):''','''def heat(s,draw,c):
    for sc,col in ((1,FR[0]),(.8,FR[1]),(.55,FR[2]),(.28,FR[3])):
        m,md=mask(); draw(md,sc); p=m.load(); q=s.load()
        for y in range(H_):
            for x in range(W_):
                if p[x,y]: q[x,y]=col
def fx_fire(s,k,t,m0,tg):''')
i=s.index('        u=(t-12)/6.5; R=(3.5,5,6.5)[k]'); j=s.index('        if k==2:\n            for sg in (-1,1):\n                v=u-.12')
s=s[:i]+'''        u=(t-12)/6.5; R=(4,5.5,7)[k]; hh=(7,11,5)[k]
        p=arc(m0,tg,u,hh)
        def ball(md,sc):
            for j in range(22):
                v=u-j*.017*(.4+sc*.6)
                if v<0: break
                q=arc(m0,tg,v,hh); circ(md,(q[0],q[1]+math.sin(j*.9-t*2)*j*.2),R*sc*(1-j/24)**.9)
            for sg in (-1,1):
                md.polygon([(p[0],p[1]+sg*R*sc),(p[0]+R*sc*(2.2+(t+sg)%2*.6),p[1]+sg*R*sc*1.5),(p[0]+R*sc*.8,p[1])],fill=255)
        heat(s,ball,0)
'''+s[j:]
s=s.replace('''        u=(t-19)/5; m,md=mask()
        flames(md,tg[0],tg[1]+5,(13,19,28)[k]*math.sin(min(1,u*.9+.18)*math.pi),(6,9,13)[k],t*1.4); paint(s,m,FR)''','''        u=(t-19)/5; H=(13,19,28)[k]*math.sin(min(1,u*.9+.18)*math.pi)
        heat(s,lambda md,sc: flames(md,tg[0],tg[1]+5,H*sc,(6,9,13)[k]*sc,t*1.4),0)''')
s=s.replace("md.ellipse([x-wd-2,y-2,x+wd+2,y+4],fill=255)","md.ellipse([x-wd-2,y-2*wd/8,x+wd+2,y+4],fill=255)")
# da to hon
s=s.replace("rock(s,p,(3.5,6)[k],t*1.3)","rock(s,p,(5,8)[k],t*1.3)").replace("rock(s,(m0[0]-2,m0[1]+2),(t-9)+k,t)","rock(s,(m0[0]-3,m0[1]+2),(t-8)*1.4+k*1.5,t)")
open('five.py','w').write(s)
