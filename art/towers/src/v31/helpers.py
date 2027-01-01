import sys,math; sys.path.insert(0,'../v4'); import lib
from lib import Art,cap,ell,bez
lib.N=64; OUT=lib.OUT
from PIL import Image,ImageDraw
BL=['#0c2458','#14468e','#2074c4','#42a8e8','#a4e4ff']
TE=['#08343c','#0e6268','#17968e','#3cc8ae','#a8f4d8']
RD=['#5a1210','#9a2414','#d8481c','#f87c28','#ffc060']
GD=['#6a3408','#a8600c','#e09a18','#ffcc34','#fff08c']
CR=['#8a7a8a','#c8bcc8','#ece4ec','#fffaf0','#ffffff']
ST=['#2f2b3c','#4a475c','#6d6a7e','#95919f','#c4c0c4']
def base(a):
    a.part([ell(32,57,21,6)],ST[:4],bias=-.1); a.part([ell(32,54,21,6)],ST[1:])
    a.part([ell(32,52.5,17,4.4)],BL[1:4],rim=False)
    for x in (18,32,46): a.px(x,59,BL[3]); a.px(x,60,BL[2])
def splash(a,y=52,n=1):
    for x,r in [(16,5),(48,5),(23,3.4),(41,3.4)]: a.part([ell(x,y,r,r*.62)],BL[2:])
    for x,yy in [(9,y-7),(55,y-9),(13,y-13),(52,y-3)][:2+n]:
        a.px(x,yy,BL[4]); a.px(x,yy+1,BL[3]); a.px(x,yy+2,BL[2])
def eye(a,x,y,r=3):
    a.part([ell(x,y,r+1,r+1.2)],['#ffffff']*2,rim=False,flat=0)
    for yy in range(y-r,y+r+1):
        for xx in range(x-r,x+r+1):
            if (xx-x)**2+(yy-y)**2<=r*r-1: a.px(xx,yy,'#180c24')
    a.px(x-1,y-1,'#ffffff'); a.px(x-2+1,y-2+1,'#ffffff'); a.px(x+1,y+1,'#8ac8ff')
def scales(a,H,col,step=5):
    for (x,y) in H:
        row=y//3; off=(row%2)*(step//2)
        if y%3==0 and (x+off)%step in (1,2): a.px(x,y,col)
        if y%3==1 and (x+off)%step==0: a.px(x,y,col)
