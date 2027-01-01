from PIL import Image
g=Image.open('ca chep dong.gif'); fr=[]
for t in range(g.n_frames): g.seek(t); fr.append(g.convert('RGB').copy())
for n,ts in (('check',(12,15,17)),('check2',(19,20,22))):
    W=Image.new('RGB',(2100,1252))
    for i,t in enumerate(ts): W.paste(fr[min(t,len(fr)-1)],(i*700,0))
    W.resize((1050,626)).save(n+'.png')
