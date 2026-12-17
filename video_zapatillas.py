# Video TikTok 17/12: zapatillas para las luces de las fiestas (tienda ids 324, 326, 328; precios verificados 17/12). 12 s, 1080x1920.
from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess, os, tempfile
R=os.path.dirname(os.path.abspath(__file__))+'/'; A=R+'assets/'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); BG=(32,32,32); WH=(255,255,255); W,H=1080,1920; FPS=30
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
def center(d,t,y,f,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
logo=Image.open(A+'logo_orig.png').convert('RGBA')
def pill(d,y,t,f,h):
    w=d.textlength(t,font=f)+90
    d.rounded_rectangle(((W-w)/2,y,(W+w)/2,y+h),40,fill=OR); center(d,t,y+(h-f.size*1.4)/2,f,(20,20,20))
def foto(n):
    im=Image.open(A+'electricidad/'+n).convert('RGB')
    if n in ('elec-000501.jpg','elec-000504.jpg'): ImageDraw.Draw(im).rectangle((int(im.width*(0.855 if n=='elec-000504.jpg' else 0.93)),0,im.width,im.height),fill=(255,255,255))  # tapa flechas de captura
    return im
def producto(n,titulo,sub,precio):
    im=foto(n)
    def fn(k):
        c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
        center(d,titulo,150,bold(92),WH); center(d,sub,275,med(46),OR)
        s=min(940/im.width,940/im.height)*(0.97+0.05*k)
        p=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
        card=Image.new('RGB',(960,960),(255,255,255)); card.paste(p,((960-p.width)//2,(960-p.height)//2))
        m=Image.new('L',(960,960),0); ImageDraw.Draw(m).rounded_rectangle((0,0,959,959),50,fill=255)
        c.paste(card,(60,400),m)
        pill(d,1450,precio,bold(120),180); center(d,'Con interruptor y cable · multinorma',1680,med(36),(210,210,210)); return c
    return fn
def gancho(k):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    center(d,'¿Te alcanzan',560,bold(104),WH); center(d,'los enchufes',690,bold(120),OR)
    center(d,'para las luces?',830,bold(104),WH)
    pill(d,1100,'Zapatillas para las fiestas',bold(58),130); return c
def cierre(k):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    center(d,'¿Cuál te llevás?',330,bold(110),WH)
    center(d,'Star\'s 4 tomas · TOP 4 · TOP 6',500,med(44),OR)
    center(d,'Pedila por WhatsApp',700,bold(68),WH); center(d,'351 349 8646',805,bold(100),OR)
    center(d,'Recta Martinoli 8791 · Córdoba',990,med(46),WH)
    center(d,'Pagando en efectivo',1110,med(52),OR); center(d,'tenés descuento',1180,med(52),OR)
    lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1400,840,1580),30,fill=(250,246,242))
    c.paste(lg,(240+(600-lg.width)//2,1400+(180-lg.height)//2),lg); return c
escenas=[(gancho,2.2),(producto('elec-007060.jpg','ZAPATILLA STAR\'S','4 tomas','$16.890'),2.3),
 (producto('elec-000501.jpg','ZAPATILLA TOP','4 tomas','$21.435'),2.3),(producto('elec-000504.jpg','ZAPATILLA TOP','6 tomas','$26.035'),2.3),(cierre,2.9)]
tmp=tempfile.mkdtemp(); n=0
for fn,secs in escenas:
    N=int(round(secs*FPS))
    for i in range(N): fn(i/N).save(f'{tmp}/f{n:04d}.jpg',quality=92); n+=1
sr=44100; dur=n/FPS; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
def nota(f,ini,largo,dec,vol):
    s=int(ini*sr); tt=np.arange(min(int(largo*sr),len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2.76*f*tt)*np.exp(-6*tt))*np.exp(-dec*tt)*np.minimum(1,tt*300)*vol
mel=[523.25,659.25,783.99,659.25, 587.33,698.46,880,698.46, 659.25,783.99,1046.5,783.99, 587.33,493.88,523.25,523.25]
bajo=[130.81,146.83,164.81,98.0]; step=0.23
for i in range(int(dur/step)):
    nota(mel[i%16],i*step,0.7,5,0.3)
    if i%4==0: nota(bajo[(i//4)%4],i*step,0.9,4,0.3)
    if i%2==1: nota(2093,i*step,0.12,35,0.06)
y*=np.minimum(1,(dur-t)/1.0)
w=wave.open(f'{tmp}/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y/np.abs(y).max()*0.6*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%04d.jpg','-i',f'{tmp}/m.wav',
 '-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',
 R+'2026-12-17_zapatillas_fiestas.mp4'],check=True)
