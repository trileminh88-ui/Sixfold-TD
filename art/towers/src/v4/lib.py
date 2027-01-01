import sys, math; sys.path.insert(0,'/home/claude/skills/pixel-art-studio/scripts')
from pixelstudio import Sprite
N=64
OUT='#24101c'
BAYER=[[0,2],[3,1]]
def cap(ax,ay,bx,by,ra,rb=None): return ('c',ax,ay,bx,by,ra,ra if rb is None else rb)
def ell(cx,cy,rx,ry,rot=0): return ('e',cx,cy,rx,ry,rot)
def bez(p,r0,r1,n=10):
    out=[];prev=None
    for i in range(n+1):
        t=i/n;u=1-t
        x=sum(c*p[k][0] for k,c in enumerate((u**3,3*u*u*t,3*u*t*t,t**3)))
        y=sum(c*p[k][1] for k,c in enumerate((u**3,3*u*u*t,3*u*t*t,t**3)))
        r=r0+(r1-r0)*t
        if prev: out.append(cap(prev[0],prev[1],x,y,prev[2],r))
        prev=(x,y,r)
    return out
def height(pr,x,y):
    if pr[0]=='c':
        _,ax,ay,bx,by,ra,rb=pr
        dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
        t=0 if L==0 else max(0,min(1,((x-ax)*dx+(y-ay)*dy)/L))
        r=ra+(rb-ra)*t; d=math.hypot(x-ax-dx*t,y-ay-dy*t)
        return math.sqrt(r*r-d*d) if d<=r else None
    _,cx,cy,rx,ry,rot=pr
    c,s=math.cos(rot),math.sin(rot); X=(x-cx)*c+(y-cy)*s; Y=-(x-cx)*s+(y-cy)*c
    q=(X/rx)**2+(Y/ry)**2
    return math.sqrt(1-q)*min(rx,ry) if q<=1 else None
class Art:
    def __init__(s): s.g={}
    def part(s,prims,ramp,rim=True,flat=None,bias=0.0):
        H={}
        for y in range(N):
            for x in range(N):
                hs=[h for h in (height(p,x+.5,y+.5) for p in prims) if h is not None]
                if hs: H[(x,y)]=max(hs)
        before=dict(s.g)
        for (x,y),h in H.items():
            gx=(H.get((x+1,y),0)-H.get((x-1,y),0))/2; gy=(H.get((x,y+1),0)-H.get((x,y-1),0))/2
            m=math.sqrt(gx*gx+gy*gy+1); v=(gx*0.52+gy*0.66+0.54)/m
            v=max(0,min(.999,v*0.62+0.36+bias))
            if flat is not None: i=flat
            else:
                f=v*len(ramp); i=int(f)
                fr=f-i
                if fr>0.8 and (x+y)%2==0 and i<len(ramp)-1: i+=1
            s.g[(x,y)]=ramp[i]
        if rim:
            for (x,y) in H:
                for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
                    q=(x+a,y+b)
                    if q not in H and q in before:
                        s.g[(x,y)]=ramp[0]; break
        return H
    def poly(s,pts,col,only=None):
        from PIL import Image,ImageDraw
        m=Image.new('1',(N,N)); ImageDraw.Draw(m).polygon(pts,fill=1)
        for y in range(N):
            for x in range(N):
                if m.getpixel((x,y)) and (only is None or (x,y) in only): s.g[(x,y)]=col
    def line(s,a,b,col):
        n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))or 1
        for i in range(n+1): s.g[(round(a[0]+(b[0]-a[0])*i/n),round(a[1]+(b[1]-a[1])*i/n))]=col
    def px(s,x,y,c): s.g[(x,y)]=c
    def rect(s,x0,y0,x1,y1,c):
        for x in range(x0,x1+1):
            for y in range(y0,y1+1): s.g[(x,y)]=c
    def save(s,name):
        sp=Sprite(N,N)
        for (x,y),c in s.g.items():
            if 0<=x<N and 0<=y<N: sp.px(x,y,c)
        sp.outline(OUT,where='outside'); sp.save_png(name+'.png')
STONE=['#2f2b3c','#4a475c','#6d6a7e','#95919f','#c4c0c4']
def pedestal(a,cx,top,rx,ry,h):
    for y in range(N):
        for x in range(N):
            u=(x+.5-cx)/rx
            if abs(u)>1: continue
            k=ry*math.sqrt(1-u*u)
            if top<=y<=top+h+k:
                i=3 if u<-0.55 else 2 if u<0.25 else 1 if u<0.75 else 0
                a.g[(x,y)]=STONE[i]
                if y>=top+h+k-1.5: a.g[(x,y)]=STONE[0]
    for x in range(int(cx-rx)+3,int(cx+rx)-2,6):
        u=(x-cx)/rx; y=int(top+h*0.55+ry*math.sqrt(max(0,1-u*u)))
        for dx,dy in ((0,-1),(-1,0),(1,0),(0,1)): a.g[(x+dx,y+dy)]='#d9a441' if u<0.3 else '#9a6a28'
    for y in range(N):
        for x in range(N):
            q=((x+.5-cx)/rx)**2+((y+.5-top)/ry)**2
            if q<=1: a.g[(x,y)]=STONE[4] if q>0.72 and y<top+1 else STONE[3] if q<0.72 else STONE[2]
