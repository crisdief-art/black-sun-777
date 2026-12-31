import numpy as np, scipy.io.wavfile as w, subprocess as sp
from scipy.signal import fftconvolve,butter,sosfiltfilt
r=48000;DRY={};F='/home/claude/black-sun-777/videos/c01/filme.mp4'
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
_,bed=w.read('bed1.wav');bed=bed.astype(float)/32768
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
    o+=vo;w.write('m.wav',r,o.astype(np.float32))
    sp.run(['ffmpeg','-v','error','-y','-i',F,'-i','m.wav','-map','0:v','-map','1:a','-c:v','copy','-af','alimiter=limit=0.8:attack=3:release=60:level=false','-c:a','aac','-b:a','192k','-movflags','+faststart',name+'.mp4'],check=True)


make('c01_novo',[('e.mp3',[(0.17,1.97)],2.68,2.2)],[('e.mp3',[(7.98,10.0)],9.0,3)],.93,.84)
