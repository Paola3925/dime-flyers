# Video "Dime ilumina al Club Sportivo Bolívar" (reflectores LED 300 W, instalación Lusso Construcción).
# 1080x1920, 30 fps, música sintetizada sin derechos + voz de Diego. Uso: python3 video_bolivar.py
# Pedidos de la dueña: sin perros (clip descartado), sin el balde con trapo sobre el parquet (tramos cortados),
# sin el audio del encendido ("dale ya" silenciado: se usa solo música), voz de Diego audible.
import os,sys,wave,subprocess,shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import flyers_deco as fd
from flyers_deco import bold,med,BG,OR,logo
R=fd.HERE+'/'; O=R+'assets/originales/bolivar/'; TMP='/tmp/vbol'; FPS=30; W,H=1080,1920
shutil.rmtree(TMP,ignore_errors=True); os.makedirs(TMP)
def run(*a): subprocess.run(['ffmpeg','-y','-loglevel','error',*a],check=True)
WHITE=(255,255,255); DARK=(20,20,20)

def overlay(lines,pos='bottom',size=(84,44)):
    """PNG transparente con banda inferior: barra naranja + título blanco + subtítulo naranja."""
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    title,sub=lines
    tf=bold(size[0]); sf=med(size[1])
    tl=title.split('\n'); y0=1480 if pos=='bottom' else 150
    bh=60+len(tl)*(size[0]+14)+(size[1]+30 if sub else 0)
    grad=Image.new('RGBA',(W,bh+120),(0,0,0,0)); gd=ImageDraw.Draw(grad)
    for i in range(bh+120): gd.line((0,i,W,i),fill=(15,15,15,int(215*min(1,i/120))) if pos=='bottom' else (15,15,15,int(215*min(1,(bh+120-i)/120))))
    ov.alpha_composite(grad,(0,y0-120 if pos=='bottom' else y0-60))
    y=y0; d.rectangle((60,y,150,y+6),fill=OR); y+=26
    for l in tl: d.text((60,y),l,font=tf,fill=WHITE); y+=size[0]+14
    if sub: d.text((62,y+6),sub,font=sf,fill=OR)
    return ov
def sub_png(txt):
    """Subtítulo centrado para la voz de Diego."""
    ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov); f=bold(54)
    words=txt.split(); lines=[]; cur=''
    for w_ in words:
        t=(cur+' '+w_).strip()
        if d.textlength(t,font=f)>900: lines.append(cur); cur=w_
        else: cur=t
    lines.append(cur); y=1350
    for l in lines:
        tw=d.textlength(l,font=f); d.rounded_rectangle(((W-tw)/2-24,y-8,(W+tw)/2+24,y+70),18,fill=(15,15,15,200))
        d.text(((W-tw)/2,y),l,font=f,fill=WHITE); y+=86
    return ov

def photo_clip(name,src,dur,z0=1.0,z1=1.12,ovl=None,focus=0.5,fit_blur=False):
    im=Image.open(src).convert('RGB'); n=int(dur*FPS)
    for i in range(n):
        z=z0+(z1-z0)*i/max(1,n-1)
        if fit_blur:  # foto apaisada: fondo desenfocado + foto entera centrada
            bg=fd.cover(im,W,H).filter(ImageFilter.GaussianBlur(30)) if i==0 else bg
            r=W/im.width*z; fg=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS)
            fr=bg.copy(); fr.paste(fg,((W-fg.width)//2,(H-fg.height)//2-120))
        else:
            r=max(W/im.width,H/im.height)*z; fg=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS)
            x=int((fg.width-W)*focus); y=(fg.height-H)//2; fr=fg.crop((x,y,x+W,y+H))
        if ovl is not None:
            a=min(1,i/12); o=ovl.copy(); o.putalpha(o.getchannel('A').point(lambda v:int(v*a))); fr=Image.alpha_composite(fr.convert('RGBA'),o).convert('RGB')
        fr.save(f'{TMP}/{name}_{i:04d}.jpg',quality=92)
    run('-framerate',str(FPS),'-i',f'{TMP}/{name}_%04d.jpg','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'{TMP}/{name}.mp4')

def video_clip(name,src,ss,dur,ovl=None,ovl_from=0.3,extra='',pre=''):
    vf=f'{pre}scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1{extra}'
    if ovl is not None:
        ovl.save(f'{TMP}/{name}_ov.png')
        run('-ss',str(ss),'-t',str(dur),'-i',src,'-loop','1','-i',f'{TMP}/{name}_ov.png','-filter_complex',
            f'[0:v]{vf}[v];[1:v]format=rgba,fade=in:st={ovl_from}:d=0.4:alpha=1[o];[v][o]overlay=0:0:shortest=1',
            '-an','-t',str(dur),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'{TMP}/{name}.mp4')
    else:
        run('-ss',str(ss),'-t',str(dur),'-i',src,'-vf',vf,'-an','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',f'{TMP}/{name}.mp4')

# 1) Fachada del club (3 s)
photo_clip('s1',O+'club_frente.jpg',3.0,1.0,1.10,overlay(('DIME ILUMINA\nAL CLUB SPORTIVO\nBOLÍVAR','Villa Carlos Paz'),size=(82,44)),focus=0.35)
# 2) Armado de reflectores + andamios (4,5 s)
photo_clip('s2a',O+'reflectores_armado.jpg',1.5,1.05,1.15,overlay(('REFLECTORES\nLED 300 W',''),pos='bottom'))
photo_clip('s2b',O+'andamio_2.jpg',1.5,1.0,1.10,overlay(('INSTALACIÓN\nPROFESIONAL','Lusso Construcción')))
photo_clip('s2c',O+'andamio_1.jpg',1.5,1.10,1.0,overlay(('INSTALACIÓN\nPROFESIONAL','Lusso Construcción')))
# 3) Encendido: 2,5 s a oscuras + flash + 4 s con luz (audio original descartado)
LUZ=overlay(('¡SE HIZO\nLA LUZ!','Reflectores LED 300 W · Dime'),pos='top')
video_clip('s3',O+'encendido.mp4',5.5,3.9,LUZ,ovl_from=2.6)  # corta antes de que se vea el trapo en el piso
# 4) Recorrida con las luces prendidas (4,5 s)
video_clip('s4',O+'recorrida_luces.mp4',0.0,2.4,LUZ,ovl_from=0)  # después de 2,4 s aparece el balde
# 4b) Encestada (pedido de la dueña): recorte de la parte de arriba (aro) para que NO aparezcan los perros
#     (están solo en el 25 % de abajo del cuadro), en cámara lenta, con placa.
ARO=os.environ.get('ARO_SRC','/tmp/vbol_aro_src.mp4')  # el original no se guarda en el repo (tiene a las mascotas)
video_clip('s4b',ARO,0.0,4.1,overlay(('CADA DOBLE,\nBIEN ILUMINADO','Reflectores LED 300 W · Dime')),ovl_from=0.2,
           pre='crop=777:1382:303:0,setpts=1.6*PTS,')
# 5) Diego: 5,2 s en cámara (antes de que aparezca el balde) y su voz sigue sobre tomas sin balde
DIEGO_T=None
video_clip('s5a',O+'diego_sombras.mp4',0.0,5.2,extra=',eq=brightness=0.02:contrast=1.05,unsharp=5:5:0.8')
video_clip('s5b',O+'paneo_carteles.mp4',5.6,5.4)
# 6) Cartel de Dime en el club (1,1 s)
video_clip('s6',O+'cartel_dime.mp4',0.0,1.1)
# 7) Cierre (4 s): logo Dime + logo Lusso + datos
def end_card():
    c=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(c)
    d.text((60,220),'Iluminación profesional',font=med(46),fill=(210,210,210))
    d.text((60,290),'PARA TU CLUB,',font=bold(86),fill=WHITE); d.text((60,390),'COMERCIO O CASA',font=bold(86),fill=OR)
    box=Image.new('RGB',(960,300),(248,246,242)); lg=logo.copy(); lg.thumbnail((820,240)); box.paste(lg,((960-lg.width)//2,(300-lg.height)//2),lg)
    m=Image.new('L',box.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,959,299),36,fill=255); c.paste(box,(60,560),m)
    d.text((60,900),'Instalación:',font=med(40),fill=(210,210,210))
    lu=Image.open(O+'logo_lusso.jpg').convert('RGB'); lu.thumbnail((620,460)); c.paste(lu,((W-lu.width)//2,960))
    d.rounded_rectangle((60,1500,1020,1740),36,fill=OR)
    d.text((100,1525),'Pedí por WhatsApp',font=med(40),fill=DARK); d.text((100,1575),'351 349 8646',font=bold(84),fill=DARK)
    d.text((100,1680),'Recta Martinoli 8791 · Córdoba',font=med(34),fill=DARK)
    return c
ec=end_card(); ec.save(TMP+'/end.png')
run('-loop','1','-i',TMP+'/end.png','-t','4','-vf',f'fps={FPS},fade=in:st=0:d=0.4','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',TMP+'/s7.mp4')

order=['s1','s2a','s2b','s2c','s3','s4','s4b','s5a','s5b','s6','s7']
durs=[]
for s in order:
    out=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{TMP}/{s}.mp4'],capture_output=True,text=True).stdout
    durs.append(float(out))
with open(TMP+'/list.txt','w') as f:
    for s in order: f.write(f"file '{TMP}/{s}.mp4'\n")
run('-f','concat','-safe','0','-i',TMP+'/list.txt','-c','copy',TMP+'/video.mp4')
starts=np.cumsum([0]+durs); T=float(starts[-1]); st=dict(zip(order,starts))
t_diego=st['s5a']; t_flash=st['s3']+2.5
print('duración',round(T,2),'diego',round(t_diego,2),'flash',round(t_flash,2))

# Subtítulos de Diego (tiempos de su audio)
SUBS=[(0.0,2.6,'Esta es la manera de saber si quedó bien iluminado.'),(2.7,5.6,'No hay sombras alrededor de la persona,'),
      (5.6,9.6,'quiere decir que la luz está distribuida'),(9.6,11.4,'de manera perfecta.')]
inputs=['-i',TMP+'/video.mp4']; fc=[]; last='[0:v]'
for k,(a,b,txt) in enumerate(SUBS):
    sub_png(txt).save(f'{TMP}/sub{k}.png'); inputs+=['-i',f'{TMP}/sub{k}.png']
    fc.append(f"{last}[{k+1}:v]overlay=0:0:enable='between(t,{t_diego+a:.2f},{t_diego+b:.2f})'[v{k}]"); last=f'[v{k}]'

# Música: pop/electrónica suave y luminosa, 100 bpm, sintetizada (sin derechos)
sr=44100; t=np.arange(int(sr*T))/sr; y=np.zeros_like(t); beat=60/100; bar=beat*4
chords=[[261.63,329.63,392.0],[196.0,246.94,293.66],[220.0,261.63,329.63],[174.61,220.0,261.63]]  # C G Am F
bass=[65.41,49.0,55.0,43.65]
for k in range(int(T/bar)+1):
    s=int(k*bar*sr); L=min(int(bar*sr),len(y)-s)
    if L<=0: break
    tt=np.arange(L)/sr; env=np.minimum(1,tt/0.05)*np.exp(-0.5*tt)
    for f_ in chords[k%4]:
        for det in (0.997,1.003): y[s:s+L]+=0.05*np.sign(np.sin(2*np.pi*f_*det*tt))*env*0.5+0.05*np.sin(2*np.pi*f_*det*tt)*env
    for q in range(8):  # bajo en corcheas
        s2=s+int(q*beat/2*sr); L2=min(int(beat/2*sr),len(y)-s2)
        if L2>0: t2=np.arange(L2)/sr; y[s2:s2+L2]+=0.18*np.sin(2*np.pi*bass[k%4]*2*t2)*np.exp(-6*t2)
    for q in range(16):  # arpegio brillante
        s2=s+int(q*beat/4*sr); L2=min(int(beat/4*sr),len(y)-s2)
        if L2>0: t2=np.arange(L2)/sr; f_=chords[k%4][q%3]*2; y[s2:s2+L2]+=0.035*np.sin(2*np.pi*f_*t2)*np.exp(-14*t2)
for b in range(int(T/beat)+1):
    s=int(b*beat*sr); L=min(int(0.25*sr),len(y)-s)
    if L>0: tt=np.arange(L)/sr; y[s:s+L]+=0.45*np.sin(2*np.pi*(55+70*np.exp(-35*tt))*tt)*np.exp(-11*tt)
    if b%2==1:
        L=min(int(0.15*sr),len(y)-s)
        if L>0: y[s:s+L]+=0.12*np.random.randn(L)*np.exp(-25*np.arange(L)/sr)
    s2=int((b+0.5)*beat*sr); L=min(int(0.04*sr),len(y)-s2)
    if L>0: y[s2:s2+L]+=0.05*np.random.randn(L)*np.exp(-90*np.arange(L)/sr)
# antes del encendido: música más baja (tensión), golpe + barrido al prenderse las luces
pre=(t>=st['s3'])&(t<t_flash); y[pre]*=0.35
L=int(1.2*sr); s=int(t_flash*sr); tt=np.arange(L)/sr
y[s:s+L]+=0.9*np.sin(2*np.pi*(45+40*np.exp(-8*tt))*tt)*np.exp(-3.5*tt)+0.25*np.random.randn(L)*np.exp(-5*tt)
s0=int((t_flash-0.8)*sr); L=int(0.8*sr); tt=np.arange(L)/sr
y[s0:s0+L]+=0.15*np.random.randn(L)*(tt/0.8)**2  # barrido de subida
y/=np.abs(y).max(); y*=np.minimum(1,t/0.6)*np.minimum(1,(T-t)/1.5)
w=wave.open(TMP+'/m.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*0.8*32767).astype(np.int16).tobytes()); w.close()

# Voz de Diego: limpiar ruido, normalizar y bajar la música mientras habla (sidechain)
inputs+=['-i',TMP+'/m.wav','-i',O+'diego_sombras.mp4']
na=len(SUBS)+1
dms=int(t_diego*1000)
fc.append(f"[{na+1}:a]atrim=0:11.4,afade=out:st=11.0:d=0.4,highpass=f=90,afftdn=nf=-25,loudnorm=I=-14:TP=-1.5,adelay={dms}|{dms},apad,asplit=2[voz][sc]")
fc.append(f"[{na}:a]volume=0.55[mus];[mus][sc]sidechaincompress=threshold=0.03:ratio=10:attack=20:release=400[musd];[musd][voz]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
run(*inputs,'-filter_complex',';'.join(fc),'-map',last,'-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',
    '-c:a','aac','-b:a','192k','-ar','44100','-t',f'{T:.2f}','-movflags','+faststart',R+'2026-12-05_bolivar_iluminacion.mp4')
print('ok')
