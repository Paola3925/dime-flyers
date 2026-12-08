# Video TikTok 8/12: kermés solar 5 m $67.800. 11 s, 1080x1920, fotos de ambiente del proveedor con zoom.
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
amb=Image.open(A+'deco/kermes_ambiente.png').convert('RGB')
prod=Image.open(A+'deco/kermes_producto.png').convert('RGB')
logo=Image.open(A+'logo_orig.png').convert('RGBA')
sombrilla=amb.crop((164,584,516,1154)); galeria=amb.crop((164,8,516,574))
def full(img,z,dim=0):
    s=max(W/img.width,H/img.height)*z
    p=img.resize((int(img.width*s)+1,int(img.height*s)+1),Image.LANCZOS)
    x=(p.width-W)//2; y=(p.height-H)//2; p=p.crop((x,y,x+W,y+H))
    return Image.blend(p,Image.new('RGB',(W,H),(0,0,0)),dim) if dim else p
def pill(d,y,t,f,h):
    w=d.textlength(t,font=f)+90
    d.rounded_rectangle(((W-w)/2,y,(W+w)/2,y+h),40,fill=OR); center(d,t,y+(h-f.size*1.4)/2,f,(20,20,20))
def s1(k):   # gancho
    c=full(sombrilla,1.0+0.14*k); d=ImageDraw.Draw(c)
    center(d,'¿Tu patio',210,bold(120),WH,True); center(d,'así de noche?',355,bold(120),OR,True)
    pill(d,1420,'$67.800',bold(100),160); return c
def s2(k):
    c=full(galeria,1.14-0.12*k); d=ImageDraw.Draw(c)
    center(d,'Sin enchufes',210,bold(110),WH,True); center(d,'carga con el sol',355,med(66),OR,True)
    pill(d,1420,'Kermés solar 5 m · $67.800',bold(52),130); return c
def s3(k):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    center(d,'KERMÉS SOLAR',200,bold(104),WH); center(d,'Lámparas vintage · 5 metros',345,med(48),(210,210,210))
    d.rounded_rectangle((40,470,1040,1360),50,fill=WH)
    s=min(940/prod.width,850/prod.height)*(0.96+0.06*k)
    p=prod.resize((int(prod.width*s),int(prod.height*s)),Image.LANCZOS)
    c.paste(p,((W-p.width)//2,915-p.height//2))
    pill(d,1420,'$67.800',bold(120),180); return c
def s4(k):
    c=full(sombrilla,1.1,0.72); d=ImageDraw.Draw(c)
    center(d,'$67.800',360,bold(150),OR)
    center(d,'Pedila por WhatsApp',600,bold(68),WH); center(d,'351 349 8646',705,bold(100),OR)
    center(d,'Recta Martinoli 8791 · Córdoba',900,med(46),WH)
    center(d,'Pagando en efectivo',1040,med(52),OR); center(d,'tenés descuento',1110,med(52),OR)
    center(d,'Fotos de ambiente ilustrativas',1260,med(30),(200,200,200))
    lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1380,840,1560),30,fill=(250,246,242))
    c.paste(lg,(240+(600-lg.width)//2,1380+(180-lg.height)//2),lg); return c
tmp=tempfile.mkdtemp(); n=0
for fn,secs in [(s1,3.0),(s2,2.5),(s3,2.5),(s4,3.0)]:
    N=int(secs*FPS)
    for i in range(N): fn(i/N).save(f'{tmp}/f{n:04d}.jpg',quality=92); n+=1
# música: arpegio con campanitas sintetizado (sin derechos)
sr=44100; dur=n/FPS; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
def nota(f,ini,largo,dec,vol):
    s=int(ini*sr); tt=np.arange(min(int(largo*sr),len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.25*np.sin(2*np.pi*3*f*tt))*np.exp(-dec*tt)*np.minimum(1,tt*200)*vol
acordes=[(261.63,329.63,392.0),(220.0,261.63,329.63),(174.61,220.0,261.63),(196.0,246.94,293.66)]
step=0.25
for i in range(int(dur/step)):
    ac=acordes[(i//8)%4]; nota(ac[(0,1,2,1)[i%4]]*2,i*step,0.6,6,0.3)
    if i%4==0: nota(ac[0]/2,i*step,0.9,4,0.35)
y*=np.minimum(1,(dur-t)/1.0)
w=wave.open(f'{tmp}/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((y/np.abs(y).max()*0.6*32767).astype(np.int16).tobytes()); w.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-framerate',str(FPS),'-i',f'{tmp}/f%04d.jpg','-i',f'{tmp}/m.wav',
 '-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',
 R+'2026-12-08_kermes_solar.mp4'],check=True)
