from PIL import Image, ImageDraw, ImageFont
import colorsys
def recolor(p,mode):
    im=Image.open(p).convert('RGBA'); px=im.load()
    for y in range(im.height):
        for x in range(im.width):
            r,g,b,a=px[x,y]
            if not a: continue
            h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255); H=h*360
            # chi doi long tim xam; giu be da (thap) , mat, lua, soc
            fur = 220<=H<=300 and s>.12 and .08<l<.62
            if not fur or y>=52: continue
            if mode=='meo': n=colorsys.hls_to_rgb(350/360,l*.62+.02,.22)      # den than anh do
            else: n=colorsys.hls_to_rgb(30/360,min(.7,l*1.18),.52)            # nau dat
            px[x,y]=tuple(int(c*255) for c in n)+(a,)
    return im
cur=lambda k: [Image.open(f'{k}{i}.png').convert('RGBA') for i in (1,2,3)]
rows=[('Hiện tại',cur('meo'),cur('hh')),
      ('A · Hổ nâu đất',cur('meo'),[recolor(f'hh{i}.png','ho') for i in (1,2,3)]),
      ('B · Mèo đen than',[recolor(f'meo{i}.png','meo') for i in (1,2,3)],cur('hh'))]
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
W=Image.new('RGB',(600,3*500),(34,27,20)); d=ImageDraw.Draw(W)
for r,(name,m,h) in enumerate(rows):
    y=r*500; d.text((12,y+20),name,font=f,fill=(255,211,90),anchor='lm')
    d.rectangle([0,y+40,599,y+495],fill=(63,107,52))
    for j,ims in enumerate((m,h)):
        for i,im in enumerate(ims):
            b=im.resize((192,192),0); W.paste(b,(i*200+4,y+36+j*185),b)
    d.text((12,y+455),'cỡ trên máy:',font=f,fill=(255,255,255),anchor='lm')
    for i in range(3):
        for j,ims in enumerate((m,h)):
            sm=ims[i].resize((30,30),Image.LANCZOS); W.paste(sm,(220+i*120+j*36,y+440),sm)
W.save('phan biet meo ho.png')
