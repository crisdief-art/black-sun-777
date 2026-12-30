import cv2,numpy as np,subprocess
from PIL import Image,ImageDraw,ImageFont
FP='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def font(s,w):
    f=ImageFont.truetype(FP,s);f.set_variation_by_axes([w]);return f
def rd(p):
    c=cv2.VideoCapture(p);o=[]
    while 1:
        k,f=c.read()
        if not k:break
        o.append(f)
    return o
SEG={'7':'abc','6':'acdefg',':':''}
def seg(ch,x,y,w,h,t):
    P={'a':[(x+t*.6,y),(x+w-t*.6,y),(x+w-t*1.3,y+t),(x+t*1.3,y+t)],'d':[(x+t*1.3,y+h-t),(x+w-t*1.3,y+h-t),(x+w-t*.6,y+h),(x+t*.6,y+h)],
       'g':[(x+t,y+h/2),(x+t*1.5,y+h/2-t/2),(x+w-t*1.5,y+h/2-t/2),(x+w-t,y+h/2),(x+w-t*1.5,y+h/2+t/2),(x+t*1.5,y+h/2+t/2)]}
    for k,(sx,y0) in {'f':(x,y),'e':(x,y+h/2),'b':(x+w,y),'c':(x+w,y+h/2)}.items():
        s=1 if k in'fe' else -1;P[k]=[(sx,y0+t*.7),(sx+s*t,y0+t*1.3),(sx+s*t,y0+h/2-t*.9),(sx,y0+h/2-t*.4)]
    return P
def clock(txt,a=1):
    im=Image.new('L',(1080,1920),0);off=Image.new('L',(1080,1920),0);d=ImageDraw.Draw(im);do=ImageDraw.Draw(off)
    W,H,T=190,350,38;x=120;y=720
    for ch in txt:
        if ch==':':
            for yy in(y+100,y+215):d.rectangle([x+6,yy,x+44,yy+38],fill=255)
            x+=100;continue
        P=seg(ch,x,y,W,H,T)
        for k,p in P.items():(d if k in SEG[ch] else do).polygon(p,fill=255)
        x+=W+42
    m=np.float32(im)/255*a;o=np.float32(off)/255
    M=np.float32([[1,-.09,.09*895],[0,1,0]]);m=cv2.warpAffine(m,M,(1080,1920));o=cv2.warpAffine(o,M,(1080,1920))
    g=cv2.GaussianBlur(m,(0,0),2)+.55*cv2.GaussianBlur(m,(0,0),28)+.5*cv2.GaussianBlur(m,(0,0),110)
    r=np.zeros_like(m);h=1920-1130;r[1130:]=m[1130-h:1130][::-1];r=cv2.GaussianBlur(r,(0,0),sigmaX=10,sigmaY=26)*np.linspace(.35,0,1920)[:,None].clip(0)*1.2;r[:1130]=0
    L=(g+r)[...,None]*np.float32([.10,.09,1.0])+o[...,None]*np.float32([.018,.018,.05])
    tb=np.zeros((1920,1080,1),np.float32);tb[1130:]=.018;L+=tb
    hot=cv2.GaussianBlur(m,(0,0),3)[...,None]**3*.25;return np.clip(L+hot,0,1)
def zoom(f,z,cx=.5,cy=.5):
    h,w=f.shape[:2];M=np.float32([[z,0,w*cx*(1-z)],[0,z,h*cy*(1-z)]]);return cv2.warpAffine(f,M,(w,h),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
rng=np.random.default_rng(7);N=[rng.normal(0,.010,(960,540)).astype(np.float32) for _ in range(8)]
def grade(f,top=0,gain=1,gam=1.1,sat=.35,cut=.4):
    x=f.astype(np.float32)/255 if f.dtype==np.uint8 else f
    l=(x@np.float32([.114,.587,.299]))[...,None];x=l+(x-l)*sat;x=np.power(np.clip(x,0,1),gam)
    if top:
        t=np.linspace(0,1,x.shape[0],dtype=np.float32)[:,None,None];k=np.clip((cut-t)/(cut*.85),0,1);k=k*k*(3-2*k)*top;x=x/(1+2.4*k*l)*(1-.45*k)
    x=x*gain*np.float32([1.04,1,.95]);return x
def fit(f):return cv2.resize(f,(1097,1920),interpolation=cv2.INTER_LANCZOS4)[:,8:1088]
subs=[(.6,2.7,"I woke up at 7:77."),(5.0,6.4,"Everything had stopped."),(10.3,11.8,"Everything but me."),(14.8,15.9,"And him."),(20.6,21.8,"You're late."),(22.3,23.6,"Again.")]
def sub(t):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0));d=ImageDraw.Draw(im);f=font(52,600);w=d.textlength(t,font=f);d.text((540-w/2,1355),t,font=f,fill=(240,243,247,255),stroke_width=3,stroke_fill=(0,0,0,210));return np.float32(im)
S=[(a,z,sub(t)) for a,z,t in subs]
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -c:v libx264 -crf 15 -preset veryfast -pix_fmt yuv420p v.mp4'.split(),stdin=subprocess.PIPE)
n=0
def put(x,grain=True):
    global n
    t=n/24
    if grain:x=x+cv2.resize(N[n%8],(1080,1920))[...,None]
    f=np.clip(x,0,1)*255
    for a,z,o in S:
        if a<=t<z:
            al=o[...,3:]/255*min(1,(t-a)/.12);f=f*(1-al)+o[...,2::-1]*al
    p.stdin.write(f.astype(np.uint8).tobytes());n+=1
ck=clock('7:77');c6=clock('7:76')
for i in range(43): put(zoom(ck*(0.15 if i in(0,1,4) else 1),1+i*.0016))
F=rd('s1.mp4')
for i in range(41): put(grade(fit(F[min(i,len(F)-1)]),gain=1.0,sat=.5))
C=rd('p4.mp4');fz=140
for i in range(72):
    j=fz-15+int(i*1.25) if i<12 else fz
    f=C[min(j,len(C)-1)];put(zoom(grade(f,top=1,gain=.62,gam=1.25,sat=.2),1+max(0,i-12)*.0011,.7,.7))
P=rd('p1.mp4');pz=132
for i in range(72):
    j=pz-12+int(i*1.25) if i<10 else pz
    put(zoom(grade(P[min(j,len(P)-1)],gain=.62,gam=1.3,sat=.12),1.04+max(0,i-10)*.0014,.5,.4))
# sol negro sobre a rua congelada
f=C[fz];cr=cv2.resize(f[0:1244,330:1030],(1080,1920),interpolation=cv2.INTER_LANCZOS4)
l=cv2.cvtColor(cr,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
ph=300;sx,sy=560,250
bl=cv2.bilateralFilter(cr,9,30,9).astype(np.float32);sky=((l>.6)&(bl[...,0]-bl[...,2]>6)).astype(np.uint8)
nl,lab,st,_=cv2.connectedComponentsWithStats(sky);top=np.bincount(lab[0:20].ravel(),minlength=nl);top[0]=0;sky=(lab==top.argmax()).astype(np.uint8)
sky=cv2.morphologyEx(sky,cv2.MORPH_CLOSE,np.ones((9,9)));sm=cv2.GaussianBlur(sky.astype(np.float32),(0,0),1.6)[...,None]
base=grade(cr,gain=.55,gam=1.35,sat=.2);base=base*(1-sm)*.75+np.float32([.085,.078,.072])*sm
cv2.imwrite('sky.png',sky*255)
for i in range(84):
    e=cv2.imread(f'sun/{i:03d}.png').astype(np.float32)/255;e=cv2.resize(e,(860,860));E=np.zeros((1920,1080,3),np.float32)
    x0,y0=sx-430,sy-430+60;ys=max(0,-y0);E[max(0,y0):y0+860,x0:x0+860]=e[ys:]
    yy,xx=np.mgrid[0:1920,0:1080];dist=np.hypot(xx-sx,yy-(sy+60));disc=np.clip((430*.355-dist)/2+.5,0,1)[...,None].astype(np.float32)
    x=base*(1-disc*sm)+E*sm*.95;x+=E.mean()*.0;put(zoom(x,1.0+i*.0011,.52,.16))
F=rd('s2.mp4')
for i in range(108): put(grade(fit(F[min(i+4,len(F)-1)]),top=.9,gain=.98,gam=1.15,sat=.35))
F=rd('s3.mp4');yy,xx=np.mgrid[0:1920,0:1080];VG=(1-.62*np.clip((np.hypot((xx-540)/430,(yy-700)/640)-.55)/.9,0,1))[...,None].astype(np.float32)
for i in range(156): put(grade(fit(F[min(i,len(F)-1)]),top=.8,gain=1.0,gam=1.22,sat=.35,cut=.5)*VG)
T=24*27-n;print('relogio',T)
for i in range(T): put(zoom(ck if i<T*.45 else c6,1.05+i*.0016))
from PIL import Image as I
for j in range(72):
    im=I.open(f'../bs/end/{j:03d}.png').convert('RGB');d=ImageDraw.Draw(im)
    def tr(y,t,f,s,col):
        w=sum(d.textlength(c,font=f)+s for c in t)-s;x=540-w/2
        for c in t:d.text((x,y),c,font=f,fill=col);x+=d.textlength(c,font=f)+s
    k=max(0,min(1,(j-14)/18));tr(1260,'BLACK SUN 777',font(68,600),14,tuple(int(v*k) for v in(236,240,245)))
    k=max(0,min(1,(j-24)/16));tr(1370,'Reality is not what it seems.',font(38,400),3,tuple(int(v*k) for v in(165,172,182)))
    put(np.float32(im)[...,::-1]/255,False)
p.stdin.close();p.wait();print(n/24)
