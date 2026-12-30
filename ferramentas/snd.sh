A="aresample=48000,aformat=channel_layouts=stereo"
ffmpeg -v error -y -i v.mp4 -i mus.wav -i voz.mp3 -i s2.mp4 -f lavfi -i "aevalsrc='0.9*sin(2*PI*(38*t+9*(1-exp(-6*t))))*exp(-2.2*t)':s=48000:d=3" -filter_complex "
[1:a]$A,volume='0.75*(1-0.68*between(t,14.75,16.9))*(1-0.35*(between(t,0.4,3.9)+between(t,4.9,6.8)+between(t,8.1,9.6)))':eval=frame[m];
[2:a]$A,asplit=6[a][b][c][d][e][f];
[a]atrim=0:1.5,asetpts=N/SR/TB,adelay=500:all=1[a1];[b]atrim=1.72:3.3,asetpts=N/SR/TB,adelay=2300:all=1[b1];[c]atrim=3.48:5.3,asetpts=N/SR/TB,adelay=5000:all=1[c1];
[d]atrim=7.72:9.15,asetpts=N/SR/TB,adelay=8200:all=1[d1];[e]atrim=5.48:7.5,asetpts=N/SR/TB,adelay=14900:all=1[e1];[f]atrim=9.38:11.38,asetpts=N/SR/TB,adelay=19500:all=1[f1];
[a1][b1][c1][d1][e1][f1]amix=6:normalize=0:duration=longest,volume=1.7,aecho=0.9:0.5:55|110:0.10|0.06[vo];
[3:a]$A,atrim=0.25:4.25,asetpts=N/SR/TB,volume=0.22,afade=t=in:d=0.3,afade=t=out:st=3.5:d=0.5,adelay=4000:all=1[amb];
[4:a]$A,volume=0.7,adelay=27000:all=1[bm];
[m][vo][amb][bm]amix=4:normalize=0:duration=longest,atrim=0:30,loudnorm=I=-15:TP=-1.5:LRA=14,aresample=48000[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 192k -movflags +faststart -t 30 Black_Sun_777_Ep1_The_Sun_Didnt_Rise.mp4
