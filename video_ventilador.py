# Video TikTok 22/12: ventilador de techo Eleclu con luz LED (tienda id 50, $57.000, leido 22/12; sin ajustes que lo pisen ni SIN STOCK).
# Usa el video real de la tienda (assets/ventilador/), sin su audio, con musica sintetizada sin derechos. 15 s, 1080x1920.
from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess, os, tempfile
R=os.path.dirname(os.path.abspath(__file__))+'/'; A=R+'assets/'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); BG=(32,32,32); WH=(255,255,255); W,H=1080,1920; FPS=30
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
def center(d,t,y,f,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
tmp=tempfile.mkdtemp()
def banner(path,l1,l2):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,W,430),fill=(20,20,20,170)); d.rectangle((0,1650,W,H),fill=(20,20,20,170))
    center(d,l1,110,bold(88),WH); center(d,l2,240,bold(88),OR)
    center(d,'Recta Martinoli 8791 · Córdoba',1730,med(42),WH); center(d,'WhatsApp 351 349 8646',1795,bold(52),OR)
    im.save(path)
banner(tmp+'/b1.png','Ventilador + luz LED','en un solo equipo')
banner(tmp+'/b2.png','Luz cálida, neutra o fría','con control remoto')
SRC=A+'ventilador/ventilador_eleclu_tienda.mp4'
def seg(out,ss,dur,png):
    subprocess.run(['ffmpeg','-y','-loglevel','error','-ss',str(ss),'-t',str(dur),'-i',SRC,'-i',png,'-filter_complex',
     f'[0:v]scale={W}:{H},fps={FPS},setsar=1[v];[v][1:v]overlay=0:0,format=yuv420p[o]','-map','[o]','-an','-c:v','libx264','-preset','veryfast','-crf','20',out],check=True)
seg(tmp+'/s1.mp4',1,5,tmp+'/b1.png'); seg(tmp+'/s2.mp4',22,6,tmp+'/b2.png')
# tarjeta final
logo=Image.open(A+'logo_orig.png').convert('RGBA')
c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
center(d,'Ventilador de techo',250,bold(84),WH); center(d,'Eleclu con luz LED',350,bold(84),WH)
center(d,'6 aspas · 3 velocidades',500,med(48),OR)
w=d.textlength('$57.000',font=bold(170))+110
d.rounded_rectangle(((W-w)/2,640,(W+w)/2,860),50,fill=OR); center(d,'$57.000',665,bold(170),(20,20,20))
center(d,'Pedilo por WhatsApp',1000,bold(66),WH); center(d,'351 349 8646',1100,bold(104),OR)
center(d,'Recta Martinoli 8791 · Córdoba',1280,med(46),WH)
center(d,'Pagando en efectivo tenés descuento',1370,med(44),OR)
lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1520,840,1700),30,fill=(250,246,242))
c.paste(lg,(240+(600-lg.width)//2,1520+(180-lg.height)//2),lg); c.save(tmp+'/card.jpg',quality=92)
subprocess.run(['ffmpeg','-y','-loglevel','error','-loop','1','-framerate',str(FPS),'-t','4','-i',tmp+'/card.jpg','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20',tmp+'/s3.mp4'],check=True)
open(tmp+'/l.txt','w').write(''.join(f"file '{tmp}/s{i}.mp4'\n" for i in (1,2,3)))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',tmp+'/l.txt','-c','copy',tmp+'/v.mp4'],check=True)
# musica sintetizada sin derechos (base suave, 15 s)
sr=44100; dur=15.0; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
def nota(f,ini,largo,dec,vol):
    s=int(ini*sr); tt=np.arange(min(int(largo*sr),len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*2*f*tt))*np.exp(-dec*tt)*np.minimum(1,tt*200)*vol
mel=[392,440,523.25,440, 392,349.23,392,523.25, 440,523.25,587.33,523.25, 392,329.63,349.23,392]
bajo=[130.81,174.61,196,130.81]; step=0.3
for i in range(int(dur/step)):
    nota(mel[i%16],i*step,0.8,4,0.3)
    if i%4==0: nota(bajo[(i//4)%4],i*step,1.1,3,0.35)
y*=np.minimum(1,(dur-t)/1.0)
w=wave.open(tmp+'/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y/np.abs(y).max()*0.6*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp+'/v.mp4','-i',tmp+'/m.wav','-c:v','copy','-c:a','aac','-shortest','-movflags','+faststart',R+'2026-12-22_ventilador_techo_led.mp4'],check=True)
