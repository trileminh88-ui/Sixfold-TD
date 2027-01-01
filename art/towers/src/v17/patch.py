s=open('anim.py').read()
s=s.replace("exec(g1); exec(g2)","""i=g2.index('    for x in (9,55)'); j=g2.index('    # than ca cheo'); g2=g2[:i]+g2[j:]
exec(g1); exec(g2)""")
water='''C_EDGE,C_MID,C_LIT,C_FOAM,C_W=(28,104,184,255),(58,168,232,255),(140,220,250,255),(214,246,255,255),(255,255,255,255)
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
'''
i=s.index("P=['#0c2458"); j=s.index('def creep'); s=s[:i]+water+s[j:]
fx='''    if k==0:
        if t in (10,11,12): bubble(d,mx-1,my,t-8)
        if 13<=t<=18:
            u=(t-12)/7; pos=lambda v:(int(mx+(tx-mx)*v),int(my+(ty-my)*v-12*math.sin(v*math.pi)))
            bubble(d,*pos(u),4+t%2)
            for j,(r,lag) in enumerate(((2,.14),(1,.26))):
                if u-lag>0: x,y=pos(u-lag); bubble(d,x,y+(3 if j else -3),r)
        if 19<=t<=23:
            u=(t-19)/5; ripple(s,tx,ty+5,8+u*10,int(255*(1-u))); crown(s,d,tx,ty+3,u,8)
    if k==1:
        if t in (10,11,12): bubble(d,mx-1,my,t-9)
        if 13<=t<=18:
            u=(t-12)/6; pos=lambda v:(mx+(tx-mx)*v, my+(ty-my)*v-16*math.sin(v*math.pi))
            m,md=M()
            for j in range(40):
                v=u-j*.009
                if v<0: break
                x,y=pos(v); r=5.2*(1-j/40)**.8; md.ellipse([x-r,y-r,x+r,y+r],fill=255)
            x,y=pos(u); md.polygon([(x+2,y-5),(x-6,y-7),(x-9,y-2),(x-6,y-3),(x-3,y+1),(x,y+5)],fill=255); paint(s,m)
            d.arc([x-5,y-5,x+3,y+3],100,290,fill=C_W)
            for j in (3,7,11):
                v=u-j*.03
                if v>0: x,y=pos(v); drop(d,int(x),int(y+5+j%3))
        if 19<=t<=23:
            u=(t-19)/5; ripple(s,tx,ty+5,10+u*14,int(255*(1-u))); crown(s,d,tx,ty+3,u,12)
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
                ph=v*17-t*2.4; y2=y+math.sin(ph)*(r+2.5)
                if math.cos(ph)>-.2: md2.ellipse([x-1.4,y2-1.4,x+1.4,y2+1.4],fill=255)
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
'''
i=s.index('    if k==0:\n        if t in'); j=s.index('    return s\nf=ImageFont'); s=s[:i]+fx+s[j:]
open('anim.py','w').write(s)
