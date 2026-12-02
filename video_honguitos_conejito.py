from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess
A='/home/claude/dime-flyers/assets/'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); W,H=1080,1920
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
def center(d,t,y,f,fill):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=fill)
logo=Image.open(A+'logo_orig.png').convert('RGBA')
def card(photo,top,sub,price,name):
    c=Image.new('RGB',(W,H),(32,32,32)); d=ImageDraw.Draw(c)
    p=Image.open(A+'infantiles/'+photo).convert('RGB').resize((1000,1250))
    m=Image.new('L',(1000,1250),0); ImageDraw.Draw(m).rounded_rectangle((0,0,999,1249),50,fill=255)
    c.paste(p,(40,330),m)
    center(d,top,110,bold(78),(255,255,255)); center(d,sub,225,med(44),OR)
    d.rounded_rectangle((120,1620,960,1790),40,fill=OR)
    center(d,name,1632,med(42),(20,20,20)); center(d,price,1680,bold(92),(20,20,20))
    return c
card('honguitos.jpg','¿Luz de noche?','Velador honguito','$21.540','Velador honguito').save('a.png')
card('conejito_led.jpg','Para regalar 🎁'.replace(' 🎁',''),'Velador conejito LED','$39.900','Conejito LED').save('b.png')
c=Image.new('RGB',(W,H),(32,32,32)); d=ImageDraw.Draw(c)
center(d,'Pedilos por WhatsApp',560,bold(70),(255,255,255)); center(d,'351 349 8646',680,bold(100),OR)
center(d,'Recta Martinoli 8791 · Córdoba',860,med(46),(200,200,200))
center(d,'Pagando en efectivo',1010,med(48),OR); center(d,'tenés descuento',1070,med(48),OR)
lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1400,840,1580),30,fill=(250,246,242)); c.paste(lg,(240+(600-lg.width)//2,1400+(180-lg.height)//2),lg); c.save('c.png')
# music: music-box melody
sr=44100; dur=12.0; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
notes=[523.25,659.25,783.99,659.25,587.33,698.46,880,698.46]
step=0.375
for i in range(int(dur/step)):
    f=notes[i%len(notes)]; s=int(i*step*sr); n=int(0.9*sr); tt=np.arange(min(n,len(y)-s))/sr
    y[s:s+len(tt)]+=(np.sin(2*np.pi*f*tt)+0.3*np.sin(2*np.pi*2*f*tt))*np.exp(-4*tt)*0.25
y*=np.minimum(1,(dur-t)/1.0)
w=wave.open('m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y/np.abs(y).max()*0.6*32767).astype(np.int16).tobytes()); w.close()
