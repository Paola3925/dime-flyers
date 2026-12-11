# Videos de Paola (11/12): kermés y luces solares en 3 partes, con su voz, rótulos y placa final. Sin precios.
from PIL import Image, ImageDraw, ImageFont
import numpy as np, wave, subprocess, os, tempfile
R=os.path.dirname(os.path.abspath(__file__))+'/'; O=R+'assets/originales/solares/'
F='/usr/share/fonts/truetype/google-fonts/'
OR=(247,148,30); BG=(32,32,32); WH=(255,255,255); W,H=1080,1920
bold=lambda s: ImageFont.truetype(F+'Poppins-Bold.ttf',s)
med=lambda s: ImageFont.truetype(F+'Poppins-Medium.ttf',s)
logo=Image.open(R+'assets/logo_orig.png').convert('RGBA')
def center(d,t,y,f,fill): d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
def header(titulo,n,p):
    c=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((60,150,1020,330),36,fill=(32,32,32,225))
    center(d,titulo,163,bold(66),WH); center(d,f'Parte {n} de 3',255,med(40),OR); c.save(p)
def label(t,sub,p):
    c=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(c); h=190 if sub else 130
    f=bold(60)
    while d.textlength(t,font=f)>880: f=bold(f.size-2)
    d.rounded_rectangle((60,1370,1020,1370+h),36,fill=OR+(240,))
    center(d,t,1370+(h-(150 if sub else 86))/2,f,(20,20,20))
    if sub: center(d,sub,1370+110,med(42),(20,20,20))
    c.save(p)
def cierre(texto,p):
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    center(d,texto,360,bold(80),WH)
    center(d,'Consultá precio por WhatsApp',620,med(52),WH); center(d,'351 349 8646',720,bold(104),OR)
    center(d,'Recta Martinoli 8791 · Córdoba',920,med(46),WH)
    center(d,'Descuento especial',1060,med(52),OR); center(d,'pagando en efectivo',1130,med(52),OR)
    lg=logo.copy(); lg.thumbnail((600,160)); d.rounded_rectangle((240,1300,840,1480),30,fill=(250,246,242))
    c.paste(lg,(240+(600-lg.width)//2,1300+(180-lg.height)//2),lg); c.save(p)
def musica(dur,p):
    sr=44100; t=np.arange(int(sr*dur))/sr; y=np.zeros_like(t)
    mel=[587.33,739.99,880,739.99,659.25,783.99,987.77,783.99,739.99,880,1174.66,880,659.25,554.37,587.33,587.33]
    for i in range(int(dur/0.35)):
        s=int(i*0.35*sr); tt=np.arange(min(int(0.8*sr),len(y)-s))/sr
        y[s:s+len(tt)]+=np.sin(2*np.pi*mel[i%16]*tt)*np.exp(-5*tt)*np.minimum(1,tt*300)
    y*=np.minimum(1,(dur-t)/1.0)
    w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((y/np.abs(y).max()*0.9*32767).astype(np.int16).tobytes()); w.close()
FIN=3.0
def parte(n,src,ini,fin,titulo,rotulos,texto,nombre):
    t=tempfile.mkdtemp(); dur=fin-ini
    header(titulo,n,t+'/h.png'); cierre(texto,t+'/fin.png'); musica(dur+FIN,t+'/m.wav')
    cmd=['ffmpeg','-y','-loglevel','error','-ss',str(ini),'-t',str(dur),'-i',O+src,'-i',t+'/h.png']
    fc=[f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1[b]','[b][1:v]overlay[v0]']
    for i,(a,b,tx,sub) in enumerate(rotulos):
        label(tx,sub,f'{t}/l{i}.png'); cmd+=['-i',f'{t}/l{i}.png']
        fc.append(f"[v{i}][{i+2}:v]overlay=enable='between(t,{a-ini:.2f},{b-ini-0.01:.2f})'[v{i+1}]")
    k=len(rotulos)+2
    cmd+=['-loop','1','-framerate','30','-t',str(FIN),'-i',t+'/fin.png','-i',t+'/m.wav']
    fc+=[f'[{k}:v]format=yuv420p,setsar=1[f]',f'[v{len(rotulos)}]format=yuv420p[p]','[p][f]concat=n=2:v=1:a=0[v]',
         f'[0:a]loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{dur+FIN}[voz]',
         f'[{k+1}:a]volume=0.08[mus]','[voz][mus]amix=inputs=2:duration=longest:normalize=0[a]']
    cmd+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-c:v','libx264','-preset','medium','-crf','26',
          '-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',R+nombre]
    subprocess.run(cmd,check=True)
parte(1,'kermes.mp4',0,27.1,'KERMÉS SOLARES',[
  (0,9.08,'Kermés 10 metros','Luz de color y cálida'),(9.08,14.08,'Kermés vintage','5 metros'),
  (14.08,21.08,'Kermés 5 metros','Cálida y multicolor'),(21.08,27.1,'Se ven los filamentos',None)],
  '¿Cuál te gusta?','2026-12-11_solares_parte1.mp4')
parte(2,'solares.mp4',0,39.11,'LUCES SOLARES',[
  (0,2.54,'Todo solar',None),(2.54,10.82,'Arroz multicolor','Con su estaca'),(10.82,16.82,'Honguitos con estaca','Vienen por 2'),
  (16.82,20.23,'Flor de cerezo',None),(20.23,26.43,'Cortina 4 metros','Tiras de 0,60 m'),
  (26.43,33.21,'Cortina 3 x 3 m','De alambre, con ganchos'),(33.21,39.11,'Lluvia 3 x 3 m','Solar y USB')],
  '¿Dónde las pondrías?','2026-12-11_solares_parte2.mp4')
parte(3,'solares.mp4',39.11,73.1,'GUIRNALDAS SOLARES',[
  (39.11,42.87,'Guirnalda lineal','Cálida'),(42.87,46.4,'Pelotitas','Con control remoto'),
  (46.4,50.0,'Flor de loto','Cálida y multicolor'),(50.0,53.4,'Mariposas',None),(53.4,55.8,'Gotitas',None),
  (55.8,58.6,'Estrellitas',None),(58.6,63.4,'Abejitas',None),(63.4,69.27,'Las lineales','Miden aprox. 5 a 7 m'),
  (69.27,73.1,'Esta mide 10 metros',None)],
  '¿Cuál elegís?','2026-12-11_solares_parte3.mp4')
