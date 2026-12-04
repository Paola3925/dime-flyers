# Video TikTok 4/12: veladores infantiles $22.000 c/u (regalo). 12 s, 1080x1920, cortes rápidos con zoom.
from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess, os
R='/home/claude/dime-flyers/'; A=R+'assets/'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); BG=(32,32,32); W,H=1080,1920; FPS=30
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
def center(d,t,y,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
logo=Image.open(A+'logo_orig.png').convert('RGBA')
prods=[('prod_conejo.jpg','Conejo con overol'),('prod_astronauta.jpg','Astronauta con nube'),
       ('prod_osito.jpg','Osito'),('prod_chanchito.jpg','Chanchito con hoja'),('prod_cajon.jpg','Con bandeja')]
def frame(photo,top,sub,name,z):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    p=Image.open(A+'infantiles/'+photo).convert('RGB')
    pw,ph=1000,1250; s=max(pw/p.width,ph/p.height)*z
    p=p.resize((int(p.width*s),int(p.height*s))); x=(p.width-pw)//2; y=(p.height-ph)//2
    p=p.crop((x,y,x+pw,y+ph))
    m=Image.new('L',(pw,ph),0); ImageDraw.Draw(m).rounded_rectangle((0,0,pw-1,ph-1),50,fill=255)
    c.paste(p,(40,330),m)
    center(d,top,100,bold(76),(255,255,255)); center(d,sub,215,med(46),OR)
    d.rounded_rectangle((120,1620,960,1790),40,fill=OR)
    center(d,name,1632,med(42),(20,20,20)); center(d,'$22.000',1680,bold(92),(20,20,20))
    return c
def outro():
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    center(d,'Todos a $22.000',470,bold(90),(255,255,255))
    center(d,'Pedilos por WhatsApp',620,bold(66),(255,255,255)); center(d,'351 349 8646',720,bold(100),OR)
    center(d,'Recta Martinoli 8791 · Córdoba',900,med(46),(200,200,200))
    center(d,'Pagando en efectivo',1040,med(50),OR); center(d,'tenés descuento',1105,med(50),OR)
    lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1400,840,1580),30,fill=(250,246,242))
    c.paste(lg,(240+(600-lg.width)//2,1400+(180-lg.height)//2),lg); return c
os.makedirs('/tmp/vi',exist_ok=True); n=0
def put(img):
    global n; img.save(f'/tmp/vi/f{n:04d}.jpg',quality=92); n+=1
# 0-1.6 s: gancho con el primer producto ya en pantalla
for i in range(48): put(frame(prods[0][0],'¿Qué le regalás?','Veladores infantiles',prods[0][1],1.0+0.12*i/48))
# 5 productos x 1,6 s con zoom
for ph,name in prods[1:]+prods[:1]:
    for i in range(48): put(frame(ph,'Para regalar','Veladores infantiles',name,1.12-0.12*i/48))
o=outro()
for i in range(360-n): put(o)
# música: cajita de música sintetizada (sin derechos)
sr=44100; dur=12.0; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
notes=[659.25,783.99,880,783.99,659.25,587.33,523.25,587.33]; step=0.4
for i in range(int(dur/step)):
    f=notes[i%len(notes)]; s=int(i*step*sr); tt=np.arange(min(int(0.9*sr),len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt))*np.exp(-4*tt)*0.25
y*=np.minimum(1,(dur-t)/1.0)
w=wave.open('/tmp/vi/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y/np.abs(y).max()*0.6*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i','/tmp/vi/f%04d.jpg','-i','/tmp/vi/m.wav',
 '-c:v','libx264','-preset','veryfast','-crf','22','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',
 R+'2026-12-04_veladores_infantiles.mp4'],check=True)
