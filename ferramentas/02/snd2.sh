A="aresample=48000,aformat=channel_layouts=stereo"
python3 - <<'P'
import numpy as np,scipy.io.wavfile as w
r=48000;x=np.zeros(r*30);g=np.random.default_rng(3)
def tick(t,a):
    n=int(.09*r);k=np.arange(n)/r;s=(np.sin(2*np.pi*2300*k)*.5+np.sin(2*np.pi*3700*k)*.3+g.normal(0,.35,n))*np.exp(-k*95);i=int(t*r);x[i:i+n]+=a*s
def boom(t,a,f=36):
    n=int(2.6*r);k=np.arange(n)/r;i=int(t*r);m=min(n,len(x)-i);x[i:i+m]+=(a*np.sin(2*np.pi*(f*k+8*(1-np.exp(-6*k))))*np.exp(-2.3*k))[:m]
for t in(.25,1.25,2.25,3.25):tick(t,.42)
boom(4.0,.5,42)            # tudo para
for t in(24.35,):tick(t,.45)
tick(25.35,.75);boom(25.35,.35,46)   # o relogio volta um minuto
boom(27.0,.8)
w.write('fx.wav',r,(np.clip(x,-1,1)*32000).astype(np.int16))
P
ffmpeg -v error -y -i v.mp4 -i mus.wav -i voz.mp3 -i fx.wav -filter_complex "
[1:a]$A,volume='0.8*(1-0.42*(between(t,0.5,2.7)+between(t,4.9,6.3)+between(t,10.2,11.6)+between(t,14.7,15.7)+between(t,20.4,23.4)))':eval=frame[m];
[2:a]$A,asplit=6[a][b][c][d][e][f];
[a]atrim=0:2.2,asetpts=N/SR/TB,adelay=600:all=1[a1];[b]atrim=2.5:3.9,asetpts=N/SR/TB,adelay=5000:all=1[b1];[c]atrim=4.2:5.6,asetpts=N/SR/TB,adelay=10300:all=1[c1];
[d]atrim=5.87:6.75,asetpts=N/SR/TB,adelay=14800:all=1[d1];[e]atrim=6.92:8.05,asetpts=N/SR/TB,adelay=20600:all=1[e1];[f]atrim=8.34:9.24,asetpts=N/SR/TB,adelay=22300:all=1[f1];
[a1][b1][c1][d1][e1][f1]amix=6:normalize=0:duration=longest,volume=1.7,aecho=0.9:0.5:60|120:0.10|0.06[vo];
[3:a]$A[fx];[m][vo][fx]amix=3:normalize=0:duration=longest,atrim=0:30,loudnorm=I=-15:TP=-1.5:LRA=14,aresample=48000,alimiter=limit=0.8:level=false[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -t 30 Black_Sun_777_Ep2_7_77.mp4
