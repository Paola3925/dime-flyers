# Video TikTok 10/12: guirnaldas solares estrellas, gotas y abejas (precios de la tienda al 10/12). 12 s, 1080x1920.
from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess, os, tempfile
R=os.path.dirname(os.path.abspath(__file__))+'/'; A=R+'assets/'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); BG=(32,32,32); WH=(255,255,255); W,H=1080,1920; FPS=30
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
def center(d,t,y,f,fill,sh=False):
    x=(W-d.textlength(t,font=f))/2
    d.text((x,y),t,font=f,fill=fill,**({'stroke_width':5,'stroke_fill':(0,0,0)} if sh else {}))
img=lambda n: Image.open(A+'deco/'+n+'.png').convert('RGB')
est,got,abe=img('estrella_solar'),img('gota_solar'),img('abeja_solar')
logo=Image.open(A+'logo_orig.png').convert('RGBA')
def full(im,box,z,dim=0):
    im=im.crop(box); s=max(W/im.width,H/im.height)*z
    p=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(p.width-W)//2; y=(p.height-H)//2; p=p.crop((x,y,x+W,y+H))
    return Image.blend(p,Image.new('RGB',(W,H),(0,0,0)),dim) if dim else p
def card(im,k):
    c=Image.new('RGB',(W,H),BG); s=min(1000/im.width,980/im.height)*(0.96+0.05*k)
    p=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    m=Image.new('L',p.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),50,fill=255)
    c.paste(p,((W-p.width)//2,920-p.height//2),m); return c
def pill(d,y,t,f,h):
    w=d.textlength(t,font=f)+90
    d.rounded_rectangle(((W-w)/2,y,(W+w)/2,y+h),40,fill=OR); center(d,t,y+(h-f.size*1.4)/2,f,(20,20,20))
def producto(im,titulo,sub,precio):
    def fn(k):
        c=card(im,k); d=ImageDraw.Draw(c)
        center(d,titulo,170,bold(110),WH); center(d,sub,320,med(54),OR)
        pill(d,1470,precio,bold(120),180); return c
    return fn
def gancho(k):
    c=full(abe,(0,0,985,640),1.0+0.14*k,0.12); d=ImageDraw.Draw(c)
    center(d,'Luces en el patio',230,bold(98),WH,True); center(d,'¿sin enchufe?',360,bold(118),OR,True)
    pill(d,1420,'Guirnaldas solares',bold(70),140); return c
def cierre(k):
    c=full(abe,(0,0,985,640),1.12,0.78); d=ImageDraw.Draw(c)
    center(d,'¿Cuál elegís?',300,bold(116),WH)
    center(d,'Estrellas · Gotas · Abejas',470,med(54),OR)
    center(d,'Pedila por WhatsApp',680,bold(68),WH); center(d,'351 349 8646',785,bold(100),OR)
    center(d,'Recta Martinoli 8791 · Córdoba',970,med(46),WH)
    center(d,'Pagando en efectivo',1090,med(52),OR); center(d,'tenés descuento',1160,med(52),OR)
    center(d,'Fotos ilustrativas',1280,med(30),(200,200,200))
    lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1380,840,1560),30,fill=(250,246,242))
    c.paste(lg,(240+(600-lg.width)//2,1380+(180-lg.height)//2),lg); return c
escenas=[(gancho,2.2),(producto(est,'ESTRELLAS','Solar · 5 metros','$14.500'),2.3),
 (producto(got,'GOTAS','Solar · 5 metros','$16.500'),2.3),(producto(abe,'ABEJAS','Solar · 7 metros','$26.600'),2.3),(cierre,2.9)]
tmp=tempfile.mkdtemp(); n=0
for fn,secs in escenas:
    N=int(round(secs*FPS))
    for i in range(N): fn(i/N).save(f'{tmp}/f{n:04d}.jpg',quality=92); n+=1
# música: campanitas alegres sintetizadas (sin derechos)
sr=44100; dur=n/FPS; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
def nota(f,ini,largo,dec,vol):
    s=int(ini*sr); tt=np.arange(min(int(largo*sr),len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2.76*f*tt)*np.exp(-6*tt))*np.exp(-dec*tt)*np.minimum(1,tt*300)*vol
mel=[587.33,739.99,880,739.99, 659.25,783.99,987.77,783.99, 739.99,880,1174.66,880, 659.25,554.37,587.33,587.33]
bajo=[146.83,164.81,185.0,110.0]; step=0.23
for i in range(int(dur/step)):
    nota(mel[i%16],i*step,0.7,5,0.3)
    if i%4==0: nota(bajo[(i//4)%4],i*step,0.9,4,0.3)
    if i%2==1: nota(2349.3,i*step,0.12,35,0.06)
y*=np.minimum(1,(dur-t)/1.0)
w=wave.open(f'{tmp}/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y/np.abs(y).max()*0.6*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%04d.jpg','-i',f'{tmp}/m.wav',
 '-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',
 R+'2026-12-10_guirnaldas_solares.mp4'],check=True)
