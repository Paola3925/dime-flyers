# Video del local (30/11): recorrido de la dueña acelerado 1,5x, rótulos, música sintetizada y cierre de marca.
# Uso: python3 video_local.py <video_origen.mp4> <carpeta_salida>
import sys,os,subprocess,numpy as np,wave
from PIL import Image,ImageDraw,ImageFont
SRC,OUT=sys.argv[1],sys.argv[2]; os.makedirs(OUT,exist_ok=True)
A='/home/claude/dime-flyers/assets/'; F='/usr/share/fonts/truetype/google-fonts/'
W,H=1080,1920; OR=(247,148,30); BG=(32,32,32)
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s); med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
logo=Image.open(A+'logo_orig.png').convert('RGBA')
def center(d,t,y,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
def pill(path,text,y,f,bg=(20,20,20,215),fg=(255,255,255,255),accent=True):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); w=d.textlength(text,font=f); pad=34
    x0=(W-w)/2-pad; d.rounded_rectangle((x0,y,x0+w+2*pad,y+f.size+36),28,fill=bg)
    if accent: d.rounded_rectangle((x0,y,x0+10,y+f.size+36),5,fill=OR+(255,))
    d.text(((W-w)/2,y+14),text,font=f,fill=fg); im.save(path)
def title(path):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((60,1090,1020,1400),36,fill=(20,20,20,225)); d.rectangle((60,1090,76,1400),fill=OR+(255,))
    d.text((110,1115),'Dime Iluminación',font=bold(72),fill=(255,255,255,255)); d.text((110,1205),'y Electricidad',font=bold(72),fill=OR+(255,))
    d.text((110,1325),'Recorré el local',font=med(36),fill=(210,210,210,255)); im.save(path)
# rótulos: (archivo, texto, inicio, fin) en segundos del video final (tiempo origen / 1,5)
caps=[('c1','Plafones y apliques',8,11),('c2','Luces decorativas',11,13.5),('c3','Lámparas de escritorio',13.5,17),('c4','Apliques de pared',19.5,22),('c6','Spots y embutidos',22.2,24.2),('c5','Colgantes',24.6,29.5)]
for n,t,a,b in caps: pill(f'{OUT}/{n}.png',t,1250,bold(56))
title(f'{OUT}/title.png'); pill(f'{OUT}/addr.png','Recta Martinoli 8791 · Córdoba',1480,med(38),accent=False)
# tarjeta final
c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
center(d,'Visitanos o pedí',400,bold(80),(255,255,255)); center(d,'por WhatsApp',500,bold(100),OR)
center(d,'351 349 8646',680,bold(96),(255,255,255)); center(d,'Recta Martinoli 8791',840,med(52),(200,200,200)); center(d,'Córdoba',905,med(52),(200,200,200))
center(d,'Horario',1130,bold(44),(255,255,255)); center(d,'Lunes a viernes de 9:30 a 19 h',1195,med(42),(200,200,200)); center(d,'Sábados de 10 a 13 h',1255,med(42),(200,200,200)); center(d,'Descuento especial pagando en efectivo',1340,med(40),OR)
lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1470,840,1650),30,fill=(250,246,242)); c.paste(lg,(240+(600-lg.width)//2,1470+(180-lg.height)//2),lg); c.save(f'{OUT}/end.png')
# música: pad + arpegio suave (sintetizada, sin derechos de autor)
SR=44100; DUR=38.0; t=np.arange(int(SR*DUR))/SR; bpm=84; beat=60/bpm
chords=[[261.63,329.63,392.0,493.88],[220.0,261.63,329.63,392.0],[174.61,220.0,261.63,329.63],[196.0,246.94,293.66,392.0]]
m=np.zeros_like(t)
for i in range(int(DUR/(beat*4))+1):
    ch=chords[i%4]; s0=i*beat*4; seg=(t>=s0)&(t<s0+beat*4); tt=t[seg]-s0
    env=np.minimum(tt/0.8,1)*np.minimum((beat*4-tt)/0.8,1)
    pad=sum(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt) for f in ch)*0.05*env
    m[seg]+=pad
    for k in range(8):
        n0=k*beat/2; mask=tt>=n0; tn=np.where(mask,tt-n0,0); f=ch[k%4]*2
        m[seg]+=np.where(mask&(tn<1.2),np.sin(2*np.pi*f*tn)*np.exp(-tn*4.0),0)*0.10
m*=np.minimum(t/2,1)*np.minimum((DUR-t)/2.5,1); m=m/np.abs(m).max()*0.55
st=np.stack([m,np.roll(m,int(0.012*SR))],1); w=wave.open(f'{OUT}/music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
# video
inp=['-i',SRC]+sum([['-loop','1','-t','40','-i',f'{OUT}/{n}.png'] for n in ['title']+[c[0] for c in caps]+['addr']],[])+['-loop','1','-t','4','-i',f'{OUT}/end.png','-i',f'{OUT}/music.wav']
names=['title']+[c[0] for c in caps]+['addr']; times={'title':(0.3,3.6),'addr':(3.8,34.5)}; times.update({n:(a,b) for n,_,a,b in caps})
fc="[0:v]setpts=PTS/1.5,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=saturation=1.1:contrast=1.04,fps=30,setsar=1,format=yuv420p[v0];"
prev='v0'
for i,n in enumerate(names):
    a,b=times[n]; fc+=f"[{prev}][{i+1}:v]overlay=0:0:enable='between(t,{a},{b})'[o{i}];"; prev=f'o{i}'
ne=len(names)+1
fc+=f"[{prev}]trim=duration=34.5,setpts=PTS-STARTPTS,fade=t=out:st=34:d=0.5:color=black[main];[{ne}:v]fps=30,format=yuv420p,setsar=1,trim=duration=3.5,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.5[end];[main]setsar=1[ms];[ms][end]concat=n=2:v=1:a=0[vout];[{ne+1}:a]atrim=0:38,afade=t=out:st=36:d=2,volume=0.85[aout]"
def run(extra,out):
    subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[vout]','-map','[aout]','-c:v','libx264','-crf','27','-maxrate','3500k','-bufsize','7000k','-preset','medium','-c:a','aac','-b:a','128k','-t','38','-movflags','+faststart',out],check=True)
run([],f'{OUT}/2026-11-30_recorrido_local.mp4')
