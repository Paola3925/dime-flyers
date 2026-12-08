# Video 8/12: Diego vuelve a encender un arbolito antiguo (lámpara 12 V). Originales sin audio en assets/originales/arbolito/.
from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess, os, tempfile, glob
R=os.path.dirname(os.path.abspath(__file__))+'/'; A=R+'assets/'; O=A+'originales/arbolito/'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); BG=(32,32,32); WH=(255,255,255); W,H=1080,1920; FPS=30
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
def center(d,t,y,f,fill,sh=False):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill,**({'stroke_width':6,'stroke_fill':(0,0,0)} if sh else {}))
def pill(d,y,t,f,h):
    w=d.textlength(t,font=f)+90
    d.rounded_rectangle(((W-w)/2,y,(W+w)/2,y+h),40,fill=OR); center(d,t,y+(h-f.size*1.4)/2,f,(20,20,20))
tmp=tempfile.mkdtemp(); n=0
def clip(src,ini,secs,l1,l2,sub):
    global n
    d0=tempfile.mkdtemp()
    subprocess.run(['ffmpeg','-v','error','-ss',str(ini),'-i',O+src,'-t',str(secs),'-vf',
        f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}','-q:v','2',d0+'/%04d.jpg'],check=True)
    for f in sorted(glob.glob(d0+'/*.jpg')):
        c=Image.open(f).convert('RGB'); d=ImageDraw.Draw(c)
        center(d,l1,200,bold(82),WH,True); center(d,l2,305,bold(82),OR,True)
        if sub: pill(d,1470,sub,bold(48),120)
        c.save(f'{tmp}/f{n:04d}.jpg',quality=92); n+=1
clip('2_diego_fuente.mp4',10.0,2.5,'Quería volver a prender','su arbolito antiguo',None)
clip('2_diego_fuente.mp4',0.0,3.0,'Diego se puso','manos a la obra','En Dime, Córdoba')
clip('2_diego_fuente.mp4',3.0,3.0,'Lleva lámpara','de 12 voltios','Se prueba con una fuente')
clip('1_cables.mp4',11.0,4.0,'Cable por cable','con paciencia',None)
clip('3_encendido.mp4',0.0,3.7,'¡Y se hizo','la luz!',None)
logo=Image.open(A+'logo_orig.png').convert('RGBA')
c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
center(d,'¿Algo no',330,bold(120),WH); center(d,'te prende?',470,bold(120),OR)
center(d,'Consultanos por WhatsApp',720,med(56),WH); center(d,'351 349 8646',815,bold(100),OR)
center(d,'Recta Martinoli 8791 · Córdoba',1010,med(46),WH)
center(d,'Lun a vie 9:30 a 19 h · Sáb 10 a 13 h',1090,med(40),(210,210,210))
lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1320,840,1500),30,fill=(250,246,242))
c.paste(lg,(240+(600-lg.width)//2,1320+(180-lg.height)//2),lg)
for i in range(int(3.5*FPS)): c.save(f'{tmp}/f{n:04d}.jpg',quality=92); n+=1
# música: campanitas sintetizadas (sin derechos); el audio original no se usa
sr=44100; dur=n/FPS; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
def nota(f,ini,largo,dec,vol):
    s=int(ini*sr); tt=np.arange(min(int(largo*sr),len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*3*f*tt))*np.exp(-dec*tt)*np.minimum(1,tt*200)*vol
acordes=[(261.63,329.63,392.0),(220.0,261.63,329.63),(174.61,220.0,261.63),(196.0,246.94,293.66)]
for i in range(int(dur/0.25)):
    ac=acordes[(i//8)%4]; nota(ac[(0,1,2,1)[i%4]]*2,i*0.25,0.6,6,0.3)
    if i%4==0: nota(ac[0]/2,i*0.25,0.9,4,0.35)
y*=np.minimum(1,(dur-t)/1.0)
w=wave.open(f'{tmp}/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y/np.abs(y).max()*0.6*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%04d.jpg','-i',f'{tmp}/m.wav',
 '-c:v','libx264','-preset','medium','-crf','23','-maxrate','5M','-bufsize','10M','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',
 R+'2026-12-08_arbolito_antiguo.mp4'],check=True)
