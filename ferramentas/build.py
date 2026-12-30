import cv2,numpy as np,subprocess,os
from PIL import Image,ImageDraw,ImageFont
FP='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(s,w):
    f=ImageFont.truetype(FP,s);f.set_variation_by_axes([w]);return f
def tracked(d,cx,y,t,f,tr,fill):
    w=sum(d.textlength(c,font=f)+tr for c in t)-tr;x=cx-w/2
    for c in t:d.text((x,y),c,font=f,fill=fill);x+=d.textlength(c,font=f)+tr
    return w
# banner
b=Image.open('banner_bg.png').convert('RGB');d=ImageDraw.Draw(b)
tracked(d,1530,630,'BLACK SUN 777',font(92,600),16,(236,240,245))
tracked(d,1530,766,'REALITY IS NOT WHAT IT SEEMS',font(32,400),11,(160,168,178));b.save('Black_Sun_777_banner_YouTube.png')
Image.open('logo.png').convert('RGB').resize((1080,1080),Image.LANCZOS).save('Black_Sun_777_logo.png')
def rd(i):
    c=cv2.VideoCapture(f's{i}.mp4');o=[]
    while 1:
        k,f=c.read()
        if not k:break
        o.append(f)
    return o
def nine(f):
    h,w=f.shape[:2];g=f.astype(int);y0=int(h*.70);r=g[y0:int(h*.90),:int(w*.6)]
    m=((r[...,2]>150)&(r[...,2]-r[...,1]>90)).astype(np.uint8)
    rows=np.where(m.sum(1)>0)[0];
    if not len(rows):return f
    # first row block only (skip reflection)
    end=rows[0]
    for q in rows:
        if q-end>14:break
        end=q
    m=m[rows[0]:end+1];cols=np.where(m.sum(0)>0)[0];gr=[[cols[0],cols[0]]]
    for q in cols[1:]:
        if q-gr[-1][1]>3:gr.append([q,q])
        else:gr[-1][1]=q
    gr=[x for x in gr if x[1]-x[0]>18]
    nine.g.append(gr)
    if len(gr)<2:return f
    a,bb=gr[1];p=5;ya,yb=y0+rows[0]-p,y0+end+p
    sub=m[:,a:bb+1];ys=np.where(sub.sum(1)>0)[0];ya,yb=y0+rows[0]+ys[0]-p,y0+rows[0]+ys[-1]+p
    P=f[ya:yb+1,a-p:bb+p+1].astype(float);R=P[::-1,::-1]
    k=np.zeros(P.shape[:2]);k[2:-2,2:-2]=1;k=cv2.GaussianBlur(k,(5,5),0)[...,None]
    f=f.copy();f[ya:yb+1,a-p:bb+p+1]=(R*k+P*(1-k)).astype(np.uint8);return f
nine.g=[]
def grade(f,i):
    x=f.astype(np.float32)/255;l=x@np.array([.114,.587,.299],np.float32);l=l[...,None]
    if i==2:x=l+(x-l)*.32;x*=np.array([1.06,1,.96],np.float32)
    if i==5:
        h=x.shape[0];t=np.linspace(0,1,h,dtype=np.float32)[:,None,None]
        top=np.clip((.40-t)/.30,0,1);top=top*top*(3-2*top)
        x=np.power(np.clip(x,0,1),1.12);l2=np.power(l,1.12)
        x=x/(1+2.6*top*l2)*(1-.50*top)*.88;x*=np.array([1.04,1,.95],np.float32)
    return (np.clip(x,0,1)*255).astype(np.uint8)
seq=[(1,0,96),(2,6,96),(4,8,96),(3,0,120),(5,12,132),(6,4,108)]
subs=[(.5,2.0,"It's nine in the morning."),(2.3,3.9,"The sun didn't rise."),(5,6.8,"And no one seems to notice."),(8.2,9.8,"Then I looked up."),(14.9,16.9,"Beautiful morning, isn't it?"),(19.5,21.6,"You weren't supposed to see it.")]
def sub(t):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=font(50,600);w=d.textlength(t,font=f)
    d.text((540-w/2,1355),t,font=f,fill=(240,243,247,255),stroke_width=3,stroke_fill=(0,0,0,210));return np.array(im)
S=[(a,z,sub(t)) for a,z,t in subs]
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p v.mp4'.split(),stdin=subprocess.PIPE)
n=0
def put(f):
    global n
    t=n/24
    for a,z,o in S:
        if a<=t<z:
            al=o[...,3:]/255*min(1,(t-a)/.12);f=(f*(1-al)+o[...,2::-1]*al).astype(np.uint8)
    p.stdin.write(f.tobytes());n+=1
for i,a,c in seq:
    F=rd(i)
    for j in range(c):
        f=F[min(a+j,len(F)-1)]
        if i==1:f=nine(f)
        f=grade(f,i);f=cv2.resize(f,(1097,1920),interpolation=cv2.INTER_LANCZOS4)[:,8:1088];put(f)
for j in range(72):
    im=Image.open(f'end/{j:03d}.png').convert('RGB');k=max(0,min(1,(j-14)/18));d=ImageDraw.Draw(im)
    tracked(d,540,1260,'BLACK SUN 777',font(68,600),14,tuple(int(v*k) for v in(236,240,245)))
    k=max(0,min(1,(j-24)/16));tracked(d,540,1370,'Reality is not what it seems.',font(38,400),3,tuple(int(v*k) for v in(165,172,182)))
    put(np.array(im)[...,::-1])
p.stdin.close();p.wait();print(n/24,nine.g[0],nine.g[50],nine.g[95])
