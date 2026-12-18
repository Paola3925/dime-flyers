# Reel 18/12: kermés/guirnalda de focos 10 m (video de Paola 17/12). Vertical 1080x1920, ~15 s, música sintetizada sin derechos.
# Precio $58.000 indicado por la dueña (18/12; el producto no está en la tienda). No se dice "solar" (no consta).
from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess, os, tempfile
R=os.path.dirname(os.path.abspath(__file__))+'/'; SRC=R+'assets/originales/kermes10m/original_paola_17dic.mp4'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); WH=(255,255,255); W,H=1080,1920
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s); med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
tmp=tempfile.mkdtemp()
def center(d,t,y,f,fill,sh=True):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill,**({'stroke_width':5,'stroke_fill':(0,0,0)} if sh else {}))
def pill(d,y,t,f,h):
    w=d.textlength(t,font=f)+90; d.rounded_rectangle(((W-w)/2,y,(W+w)/2,y+h),40,fill=OR); center(d,t,y+(h-f.size*1.4)/2,f,(20,20,20),False)
# (inicio, duración, título, subtítulo): se conserva la VOZ de Paola del video original (audio 0-13,2 s y 16,7-23,8 s)
CL=[(0.0,4.4,'KERMÉS SOLAR 10 METROS','Luces de colores'),(4.4,8.9,'CARGA USB Y PANEL SOLAR','Con diferentes modos'),
    (16.6,7.4,'RGB · CÁLIDA · FRÍA','Con control remoto para programar')]
for i,(s_,du,a,b) in enumerate(CL):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    g=Image.new('L',(W,H),0); gd=ImageDraw.Draw(g)
    for y in range(0,430): gd.line((0,y,W,y),fill=int(170*(1-y/430)))
    for y in range(H-420,H): gd.line((0,y,W,y),fill=int(170*((y-(H-420))/420)))
    im.paste((0,0,0,255),(0,0),g)
    center(d,a,150,bold(68),WH); center(d,b,255,med(46),OR)
    pill(d,1540,'$58.000',bold(84),140); center(d,'Pedilo al 351 349 8646',1710,bold(52),WH)
    im.save(f'{tmp}/ov{i}.png')
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(s_),'-t',str(du),'-i',SRC,'-i',f'{tmp}/ov{i}.png','-filter_complex',
     f"[0:v]fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}[v];[v][1:v]overlay=0:0,format=yuv420p[o]",'-map','[o]','-an','-c:v','libx264','-crf','20','-preset','veryfast',f'{tmp}/c{i}.mp4'],check=True)
# placa final
from PIL import Image as I
logo=I.open(R+'assets/logo_orig.png').convert('RGBA')
c=I.new('RGB',(W,H),(32,32,32)); d=ImageDraw.Draw(c)
center(d,'KERMÉS SOLAR 10 METROS',300,bold(70),WH,False); center(d,'Panel solar o carga USB · RGB, cálida y fría',420,med(36),(210,210,210),False); center(d,'Con control remoto',470,med(36),(210,210,210),False)
pill(d,540,'$58.000',bold(120),170); center(d,'Pedilo por WhatsApp',770,bold(64),WH,False); center(d,'351 349 8646',870,bold(110),OR,False)
center(d,'Recta Martinoli 8791 · Córdoba',1030,med(46),WH,False); center(d,'www.dimeiluminacion.com.ar',1110,med(42),OR,False)
center(d,'Pagando en efectivo tenés descuento especial',1230,med(38),(210,210,210),False)
lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1380,840,1560),30,fill=(250,246,242)); c.paste(lg,(240+(600-lg.width)//2,1380+(180-lg.height)//2),lg)
c.save(f'{tmp}/end.png')
subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-t','3.5','-i',f'{tmp}/end.png','-vf','fps=30,format=yuv420p','-c:v','libx264','-crf','20',f'{tmp}/c3.mp4'],check=True)
open(f'{tmp}/l.txt','w').write(''.join(f"file 'c{i}.mp4'\n" for i in range(4)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{tmp}/l.txt','-c','copy',f'{tmp}/v.mp4'],check=True)
sr=44100; vd=sum(c[1] for c in CL); dur=vd+3.5
# voz de Paola: se recorta del original, se limpia (filtro de graves) y se sube el volumen
parts=[]
for i,(s_,du,_,_) in enumerate(CL):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(s_),'-t',str(du),'-i',SRC,'-vn','-ac','1','-ar',str(sr),'-af','highpass=f=150,lowpass=f=7000,afftdn=nf=-30,loudnorm=I=-16:TP=-1.5:LRA=11',f'{tmp}/v{i}.wav'],check=True)
    ww=wave.open(f'{tmp}/v{i}.wav'); parts.append(np.frombuffer(ww.readframes(ww.getnframes()),dtype=np.int16).astype(float)/32768)
voz=np.concatenate(parts); n=int(sr*dur); vz=np.zeros(n); vz[:len(voz)]=voz[:n]
t=np.arange(n)/sr; y=np.zeros_like(t)
def nota(f,ini,largo,dec,vol):
    s=int(ini*sr); tt=np.arange(min(int(largo*sr),len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*3*f*tt))*np.exp(-dec*tt)*np.minimum(1,tt*200)*vol
acordes=[(261.63,329.63,392.0),(220.0,261.63,329.63),(174.61,220.0,261.63),(196.0,246.94,293.66)]
for i in range(int(dur/0.25)):
    ac=acordes[(i//8)%4]; nota(ac[(0,1,2,1)[i%4]]*2,i*0.25,0.6,6,0.3)
    if i%4==0: nota(ac[0]/2,i*0.25,0.9,4,0.35)
y/=np.abs(y).max()
env=np.where(t<vd,0.10,0.45)           # música bajita debajo de la voz, más presente en la placa final
env=np.convolve(env,np.ones(int(0.4*sr))/int(0.4*sr),mode='same')
mix=vz*0.9+y*env; mix*=np.minimum(1,(dur-t)/0.8); mix=mix/np.abs(mix).max()*0.9
w=wave.open(f'{tmp}/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{tmp}/v.mp4','-i',f'{tmp}/m.wav','-c:v','copy','-c:a','aac','-shortest','-movflags','+faststart',R+'2026-12-18_kermes_10m_colores.mp4'],check=True)
for k,tt in enumerate([1.5,7,15,22]):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(tt),'-i',R+'2026-12-18_kermes_10m_colores.mp4','-frames:v','1',f'{tmp}/p{k}.jpg'])
subprocess.run(['ffmpeg','-y','-loglevel','error']+sum([['-i',f'{tmp}/p{k}.jpg'] for k in range(4)],[])+['-filter_complex','[0][1][2][3]hstack=4,scale=1600:-1',R+'out/prev_kermes10m.jpg'])
