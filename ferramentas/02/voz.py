import numpy as np, scipy.io.wavfile as w, subprocess as sp
from scipy.signal import fftconvolve,butter,sosfiltfilt
r=48000;DRY={};F='/home/claude/crisdief-art/black-sun-777/videos/02/filme.mp4'
def seg(src,s,e,pitch,tempo):
    sp.run(['ffmpeg','-v','error','-y','-ss',str(s),'-t',str(e-s),'-i',src,'-af',f'aresample=48000,highpass=f=70,asetrate={int(48000*pitch)},aresample=48000','-ac','1','t.wav'],check=True)
    x=w.read('t.wav')[1].astype(float)/32768
    n=int(.012*r);x[:n]*=np.linspace(0,1,n);x[-n:]*=np.linspace(1,0,n);return x
def lines(src,parts,pitch,tempo,gap=.16):
    o=[]
    for s,e in parts:o+=[seg(src,s,e,pitch,tempo),np.zeros(int(gap*r))]
    return np.concatenate(o[:-1])
def norm(x,db):
    a=abs(x);m=a>a.max()*.08;return x*10**(db/20)/np.sqrt((x[m]**2).mean())
g=np.random.default_rng(7)
def ir(sec,cut):
    n=int(sec*r);t=np.arange(n)/r;x=g.normal(size=(n,2))*np.exp(-6.9*t/sec)[:,None]
    x=sosfiltfilt(butter(2,[180,cut],'band',fs=r,output='sos'),x,axis=0);return x/np.sqrt((x**2).sum(0))
S,Lg=ir(.9,2600),ir(1.9,1800)
_,bed=w.read('bed.wav');bed=bed.astype(float)/32768
def add(o,x,t):
    i=int(t*r)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=x
def make(name,el,old,ep,op):
    o=bed.copy();vo=np.zeros_like(o)
    for (src,parts,t,mx) in el:
        x=lines(src,parts,ep,1.0)
        if len(x)/r>mx:x=lines(src,parts,ep,len(x)/r/mx)
        x=norm(x,-15.5);print(name,t,'dur',round(len(x)/r,2))
        add(vo,np.repeat(x[:,None],2,1),t);add(vo,.12*fftconvolve(np.repeat(x[:,None],2,1),S,axes=0),t+.02)
    for (src,parts,t,mx) in old:
        x=norm(lines(src,parts,op,.94),-15);y=norm(lines(src,parts,op*.5,.94),-60);n=max(len(x),len(y))
        d=np.zeros(n);d[:len(x)]+=x;d[:len(y)]+=y;st=np.repeat(d[:,None],2,1);print(name,t,'velho dur',round(n/r,2))
        w.write(name+'_velho%d.wav'%int(t),r,d.astype(np.float32));add(vo,st,t);add(vo,.09*fftconvolve(st,Lg,axes=0),t+.03)
    vo[int(24.0*r):int(24.35*r)]*=np.linspace(1,0,int(24.35*r)-int(24.0*r))[:,None];vo[int(24.35*r):]=0
    o+=vo;w.write('m.wav',r,o.astype(np.float32))
    sp.run(['ffmpeg','-v','error','-y','-i',F,'-i','m.wav','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.8:attack=3:release=60:level=false','-c:a','aac','-b:a','192k','-movflags','+faststart','-t','30',name+'.mp4'],check=True)

C=[('c.mp3',[(0.06,2.32)],.55,2.75),('c.mp3',[(2.95,4.45)],4.95,1.7),('c.mp3',[(4.94,6.2)],10.25,2),('c.mp3',[(6.6,7.45)],14.75,1.2)]
Co=[('c.mp3',[(10.93,11.98)],20.55,2),('c.mp3',[(12.32,13.2)],22.25,2)]
D=[('d.mp3',[(0.08,2.42)],.55,2.75),('d.mp3',[(2.95,4.5)],4.95,1.7),('d.mp3',[(4.88,6.15)],10.25,2),('d.mp3',[(6.65,7.6)],14.75,1.2)]
Do=[('d.mp3',[(7.95,9.08)],20.55,2),('d.mp3',[(9.38,10.35)],22.25,2)]
make('777_voz_C',C,Co,.95,.84);make('777_voz_D',D,Do,.90,.84)
