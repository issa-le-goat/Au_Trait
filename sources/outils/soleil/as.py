from PIL import Image,ImageFilter
import json,re
src=open('sp.py').read();TH=eval(re.search(r'^TH=(.*)$',src,re.M).group(1));K='KQRBNP';D='/home/claude/b3/out/'
import os;os.makedirs(D,exist_ok=True)
o=Image.new('RGBA',(234*6,234))
for i,k in enumerate(K):
    im=Image.open(f'sp/o{k}.png').convert('RGBA');a=im.split()[3];x=Image.new('RGBA',im.size,(16,22,44,0));x.putalpha(a.point(lambda v:int(v*.72)));o.paste(x,(i*234,0))
o.save(D+'ombres.webp',quality=70,method=6)
C=120
for t,(n,c1,c2) in TH.items():
    s=Image.new('RGBA',(192*6,288*2))
    for j,l in enumerate('wb'):
        for i,k in enumerate(K):s.paste(Image.open(f'sp/{t}-{l}{k}.png').convert('RGBA'),(i*192,j*288))
    s.save(D+t+'.webp',quality=82,method=6)
    # apercu 4x4
    b=Image.new('RGBA',(C*4,C*4),c1)
    for y in range(4):
        for x in range(4):
            if (x+y)%2:b.paste(c2,(x*C,y*C,x*C+C,y*C+C))
    L=[('b','K',3,0),('b','P',2,1),('b','N',0,1),('w','B',1,2),('w','P',3,3),('w','R',0,3)]
    z=C/90
    for l,k,x,y in L:
        im=Image.open(f'sp/o{k}.png');m=o.crop((K.index(k)*234,0,K.index(k)*234+234,234)).resize((int(234*z),)*2);b.alpha_composite(Image.new('RGBA',b.size),(0,0));v=Image.new('RGBA',b.size);v.paste(m,(int((x+.5-.6)*C),int((y+.5-.6)*C)));b=Image.alpha_composite(b,v)
    for l,k,x,y in L:
        m=s.crop((K.index(k)*192,'wb'.index(l)*288,K.index(k)*192+192,'wb'.index(l)*288+288)).resize((int(1.2*C),int(1.8*C)),Image.LANCZOS);v=Image.new('RGBA',b.size);v.paste(m,(int((x-.1)*C),int((y+1-1.8)*C)));b=Image.alpha_composite(b,v)
    b.convert('RGB').resize((320,320),Image.LANCZOS).save(D+t+'-v.webp',quality=82,method=6)
w=Image.new('RGB',(330*3,660))
for i,t in enumerate(TH):w.paste(Image.open(D+t+'-v.webp'),(i%3*330,i//3*330))
w.save('v.png')
