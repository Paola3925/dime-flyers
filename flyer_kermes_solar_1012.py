# Flyer jue 10/12: kermés solar. Precio verificado en la tienda el 10/12 (id 76, $67.800).
from PIL import Image, ImageDraw
from flyers_deco import hero_kermes, story, HERE, A, bold, med, logo, OR, CREAM, BG
c = hero_kermes('$67.800')
d = ImageDraw.Draw(c)
d.text((590,1060), 'Descuento especial', font=med(28), fill=(255,255,255))
d.text((590,1098), 'pagando en efectivo', font=med(28), fill=(255,255,255))
# pie con dirección
d.rectangle((0,1180,1080,1350), fill=BG)
d.rounded_rectangle((60,1176,1020,1326), 30, fill=OR)
d.rounded_rectangle((78,1196,378,1306), 20, fill=CREAM)
lg = logo.copy(); lg.thumbnail((290,80))
c.paste(lg, (78+(300-lg.width)//2, 1196+(110-lg.height)//2), lg)
d.text((408,1190), 'Pedí por WhatsApp', font=med(28), fill=(20,20,20))
d.text((408,1224), '351 349 8646', font=bold(48), fill=(20,20,20))
d.text((408,1284), 'Recta Martinoli 8791 · Córdoba', font=med(23), fill=(20,20,20))
c.save(HERE+'/2026-12-10_kermes_solar.jpg', quality=93)
story(c).save(HERE+'/2026-12-10_kermes_solar_estado.jpg', quality=93)
