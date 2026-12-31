import numpy as np,subprocess as sp
def load(f):return np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
T={'a.mp3':[0,3.721,5.626,8.505,9.822,11.202,12.467,13.684,14.6],'b.mp3':[0,3.805,5.837,8.784,10.024,11.339,12.75,14.021,14.9],'old.mp3':[0,2.4,4.1,5.8,6.9,8.2,9.24],'c.mp3':[0,2.95,4.939,6.605,7.913,9.511,10.94,12.326,13.24],'d.mp3':[0,2.952,4.89,6.65,7.95,9.375,10.6]}
for f,t in T.items():
  x=load(f);pk=max(np.sqrt((x[i:i+640]**2).mean()) for i in range(0,len(x)-640,320));print(f)
  for a,e in zip(t,t[1:]):
    y=x[int(a*16000):int(e*16000)];V=[];P=[];act=[]
    for i in range(0,len(y)-640,160):
      s=y[i:i+640];q=np.sqrt((s**2).mean())
      if q<pk*.06:continue
      act.append(i/16000);s=s-s.mean();c=np.correlate(s,s,'full')[639:];c=c/c[0]*640/(640-np.arange(640));k=45+np.argmax(c[45:270]);V.append(c[k]>.6);P.append(16000/k)
    V=np.array(V);P=np.array(P);print('  %.2f fala %.2f-%.2f sonora %d%% tom %d Hz'%(a,a+act[0],a+act[-1]+.04,100*V.mean(),np.median(P[V]) if V.any() else 0))
