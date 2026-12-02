"""Lossless PNG -> WebP converter for data/c*.js (run from the data/ folder: python3 ../tools/convert_images_webp.py).
Every image is decoded again and compared pixel by pixel; it is only replaced when identical and at least 3% smaller.
Requires Pillow with WebP support. Safe to re-run: already converted images are skipped."""
import re,base64,io,glob,sys
from multiprocessing import Pool
from PIL import Image
R=re.compile(r'"(iVBOR[A-Za-z0-9+/=]{300,})"')
def conv(b):
    raw=base64.b64decode(b);im=Image.open(io.BytesIO(raw));im.load()
    a=im.convert('RGBA');o=io.BytesIO();a.save(o,'WEBP',lossless=True,quality=100,method=4,exact=True)
    w=o.getvalue()
    if len(w)>=len(raw)*0.97:return b,0
    chk=Image.open(io.BytesIO(w)).convert('RGBA')
    if chk.tobytes()!=a.tobytes():return b,0
    return base64.b64encode(w).decode(),1
def job(f):
    s=open(f,encoding='utf8').read();st=[0,0,len(s)]
    def rep(m):
        n,ok=conv(m.group(1));st[0]+=1;st[1]+=ok;return '"'+n+'"'
    t=R.sub(rep,s)
    open(f+'.tmp','w',encoding='utf8').write(t);import os;os.replace(f+'.tmp',f)
    return f,st[0],st[1],st[2],len(t)
if __name__=='__main__':
    fs=sorted(glob.glob('c*.js'))
    with Pool(1) as p:
        tot=[0,0,0,0]
        for f,n,ok,a,b in p.imap_unordered(job,fs):
            tot[0]+=n;tot[1]+=ok;tot[2]+=a;tot[3]+=b
        print(tot,1-tot[3]/tot[2])
