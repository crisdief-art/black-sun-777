import numpy as np, scipy.io.wavfile as w
from scipy.signal import correlate
from scipy.linalg import solve_toeplitz
r,f=w.read('film.wav');_,v=w.read('vold.wav')
f=f.astype(float)/32768;v=v.astype(float)/32768;n=min(len(f),len(v));f=f[:n];v=v[:n];o=f.copy()
for a,b in[(.5,3.2),(4.9,6.8),(10.2,12.1),(14.7,16),(20.5,22.1),(22.2,23.6)]:
  i,j=int(a*r),int(b*r)
  x=v[i:j,0]; 
  for c in(0,1):
    y=o[i:j,c]; cc=correlate(y,x,'full')[len(x)-1-2000:len(x)-1+2000]; lag=np.argmax(abs(cc))-2000
    L=256; xs=np.roll(x,lag-L//2)
    ac=correlate(xs,xs,'full')[len(xs)-1:len(xs)-1+L]; ac[0]*=1.0001
    xc=np.array([np.dot(y[k:],xs[:len(xs)-k]) for k in range(L)])
    h=solve_toeplitz(ac,xc); e=np.convolve(xs,h)[:len(xs)]
    # slow gain follow
    W=int(.25*r);k=np.hanning(W);g=np.convolve(y*e,k,'same')/(np.convolve(e*e,k,'same')+1e-7)
    res=y-np.clip(g,0,1.5)*e
    m=abs(e)>np.percentile(abs(e),80)
    if c==0:print(a,'lag',lag,'corr',round(np.corrcoef(y,xs)[0,1],3),'rms antes/depois(voz)',round(20*np.log10(y[m].std()),1),round(20*np.log10(res[m].std()),1))
    o[i:j,c]=res
w.write('bed.wav',r,(np.clip(o,-1,1)*32767).astype(np.int16))
