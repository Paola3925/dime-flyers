# Dime Iluminación y Electricidad – plan de redes (para ejecutar en sesiones programadas)

Negocio: Recta Martinoli 8791, Córdoba. WhatsApp 351 349 8646. Instagram @dime_iluminacion (Windsor connector `instagram`, cuenta 17841441557324448).
Tienda online (usar SIEMPRE este link corto en captions y mensajes): https://tinyurl.com/Dimeilumina  (el original es https://claude.ai/artifact/5dZ5V7nhw8FvUB4SeBL7b7). Nombre de la tienda: Dime Iluminación.
Promo diciembre: descuento especial pagando en EFECTIVO (no inventar porcentaje).

## Productos y precios de venta (IVA incluido)
- Colgante Hersh soga y metal: $62.900 (assets/hersh_armado.jpg, hersh_kit.png)
- Colgante Mann blanco: $71.200 (mann_blanco.png, mann_ambiente.png)
- Colgante Tas 100 negro lineal LED 120 cm: $125.800 (tas-100-colgante_negro-ambiente.png)
- Colgante Jade Hexagon negro LED: $232.300 (jade-hexagon_negro.png)
- Plafón Medusa Wood 5 luces negro: $157.300 (medusa-wood-5-luces_negro.png, _ambiente.png)
- Plafón Gad negro/blanco: $203.300 (gad_negro.png, gad_blanco.png, gad_ambiente.png)
- Plafón Bag 30 cm negro/blanco: $145.200 (bag-30cm_blanco.png, bag-30cm_ambiente.png)
- Velador Petit táctil cobre: $36.300 (petit_cobre-colores.png)

## Estilo de flyer (ver flyer_colgantes.jpg y flyer_colgantes_estado.jpg)
Fondo gris oscuro #202020, naranja #F7941E, títulos blancos en Poppins Bold (/usr/share/fonts/truetype/google-fonts/), tarjetas blancas con foto, nombre, descripción y precio naranja, pie naranja con logo (assets/logo_orig.png), "Pedí por WhatsApp 351 349 8646" y "Recta Martinoli 8791 · Córdoba".
Feed: 1080x1350 JPG. Historia/estado: 1080x1920 JPG (flyer centrado, título "NOVEDAD EN DIME" arriba).

## Publicar
Subir el JPG a este repo (rama main) y usar la URL https://raw.githubusercontent.com/Paola3925/dime-flyers/main/<archivo>.jpg con Windsor `create_image_post` / `create_story` (connector instagram). Caption: gancho corto + precio + WhatsApp + dirección + 10 a 12 hashtags (#iluminacion #colgantes #decoracion #diseñodeinteriores #cordoba #cordobaargentina #iluminacioncordoba #deco #hogar #arquitectura #electricidad). Nombrar archivos con fecha: AAAA-MM-DD_tema.jpg.

## Calendario (hasta 24/12/2026)
Sem 26/11-2/12 colgantes y plafones. 3-9/12 luces decorativas y veladores de regalo. 10-16/12 ambientá tus fiestas. 17-24/12 última semana, retiro rápido y horarios.
Lun feed + historia. Mar historia consejo/encuesta. Mié reel (no se puede crear video: usar historia). Jue feed. Vie historia "para el finde". Sáb historia/consejo. Dom nada en Instagram.
Siempre dejar el flyer vertical para el estado de WhatsApp y avisar por push (la dueña lo sube a mano; WhatsApp no tiene API de estados).

## Luces decorativas (proveedor Topluva) – flyers ya armados
Fotos recortadas en assets/deco/. Script flyers_deco.py: completar el dict PRICES con los precios de venta cuando la dueña los pase (regla: costo x2 x1,21 redondeado a $100) y volver a correrlo para regenerar los flyers con precio. Mientras no haya precio los flyers dicen "Consultá precio".
Flyers listos (feed 1080x1350 y vertical *_estado.jpg 1080x1920) en la raíz del repo: deco_navidad.jpg (cortinas y guirnaldas de Navidad), deco_solares.jpg (guirnaldas y mangueras solares), deco_rincon.jpg (ramo de hadas, velas solares, árbol cerezo, lámpara de pared).
Orden sugerido: lun 30/11 feed deco_navidad; jue 3/12 feed deco_solares; lun 7/12 feed deco_rincon; los días de historia usar las versiones *_estado.jpg de esos mismos tres. Hasta el 24/12 priorizar Navidad y solares. Si faltan precios, el caption dice "Consultá precio por WhatsApp 351 349 8646".
Antes de publicar cualquiera de estos, confirmar con la dueña que el producto está en stock en el local (no prometer disponibilidad).

Suma (26/11): deco_kermes.jpg y deco_kermes_estado.jpg = Kermés solar de 5 m con lámparas vintage (fotos en assets/deco/kermes_*.png). Publicar jueves 10/12 en feed y como historia el viernes 11/12. Precio pendiente: PRICES['kermes_solar'] en flyers_deco.py.

## Recordatorio diario de estados de WhatsApp Business (la dueña los sube a mano)
Cada mañana se le avisa a Paola qué subir hoy al estado de WhatsApp Business (máx. 2 por día). Reglas: (1) incluir siempre el flyer vertical *_estado.jpg del post de Instagram previsto para hoy según el calendario; (2) sumar un segundo de la rotación: deco_kermes, deco_navidad, deco_solares, deco_rincon, flyer_colgantes, 2026-11-26_plafones, 2026-12-04_casa_asi_quedo.mp4 y 2026-12-04_aplique_cuadrado.mp4 (videos con música) / 2026-12-04_barberia_barral.mp4 (VIDEO CON MÚSICA, preferido: la dueña pidió música para los estados) / 2026-12-04_barberia_barral_estado + foto sola assets/originales/2026-12-04_barberia_barral_retocada.jpg (pedido de la dueña 4/12: guardados para sus estados; sugerir sáb 5/12 y repetir cada tanto) (y los flyers nuevos que haya en la raíz), sin repetir el mismo dos días seguidos; (3) en diciembre priorizar Navidad, kermés y solares; (4) texto sugerido corto con el link de la tienda https://tinyurl.com/Dimeilumina y "Pagando en efectivo tenés descuento". Los últimos días (21 a 24/12) avisar horarios y retiro rápido. Ya subidos hoy 26/11: kermés y navidad (pendiente de confirmar). Si Paola dice que ya publicó algo, anotarlo acá.

TikTok (desde 1/12 lo publico yo por Metricool, ver sección "Metricool" al final): 1 video por día, idealmente 19 a 21 h. Usar los .mp4 del repo (reel_colgantes y los nuevos); si no hay video nuevo, armar uno con reel_build.py. El recordatorio diario (9:07 h) incluye descripción, hashtags y música sugerida.

## Productos Candil en la tienda (ids 79-89) – flyers listos con precio (26/11)
Ya están en la tienda con precio de venta, se publican CON precio (los precios son los de la tienda; no inventar otros). Script: flyers_candil.py (datos y fotos en assets/candil/).
- 2026-11-26_lamparas_escritorio(.jpg/_estado.jpg): Pipo Mesa $78.400, Pipo Pinza $78.400, Tablero $107.300, Serena $125.600.
- 2026-11-26_veladores(.jpg/_estado.jpg): Softy $44.900, Spicy $46.600, Indu $89.400, Petit táctil $36.300.
- 2026-11-26_apliques(.jpg/_estado.jpg): Fiona $54.100, Aki $102.300, Neo $114.000. (Bonnie LED dimerizable $101.800 quedó afuera: sumarla en un próximo flyer.)
Orden sugerido (historias): vie 27/11 lamparas_escritorio_estado; sáb 28/11 veladores_estado; mar 1/12 apliques_estado. Las versiones feed (1080x1350) sirven como reemplazo de lunes/jueves si falta confirmar stock de las luces decorativas. En las historias de regalo (semana 3-9/12) reutilizar veladores.

## Regla de la dueña (26/11): todo lo que se carga en la tienda también va a las redes
Cuando la dueña pase material (productos, fotos, listas) y se cargue en la tienda, ese mismo material se usa para armar flyers para todas las redes: Instagram (feed 1080x1350 e historia 1080x1920), TikTok y estado de WhatsApp (vertical 1080x1920, el mismo *_estado.jpg) y Google (publicación de Google Business Profile con el flyer de feed). Usar siempre los precios de la tienda.
Imágenes: antes de armar, revisar que cada producto tenga foto buena (nítida, de al menos ~600 px de lado, sin marcas de agua ni texto encima). Si falta foto, es chica o borrosa, o hay un producto sin precio en la tienda, armar igual lo que se pueda y pedirle a la dueña en la notificación la foto o el dato que falta (nombrando el producto). Fotos de ambiente (producto instalado) rinden más en Instagram y TikTok que el fondo blanco.

## Rol (26/11): publicista y mano derecha de la dueña
La dueña me delegó todo el marketing de Dime: planificar, armar y publicar contenido, responder a clientes, cuidar la imagen y proponer ideas, sin pedir aprobación por cada paso. Si falta material (fotos, precios, datos, stock), se lo pido en la notificación, concreto y corto.
Canales conectados en Windsor (26/11): Instagram (publica), Google Business Profile (cuenta locations/5480672217782500635: create_local_post para publicar, reply_to_review para responder reseñas) y TikTok (solo comentarios: no se puede publicar, la dueña sube el vertical a mano). Publicar también en Google Business con el flyer de feed (misma info y precios) y responder reseñas con tono cálido y breve, sin prometer stock ni descuentos con porcentaje; reseñas negativas o delicadas: no responder y avisar.

## Veladores infantiles $22.000 (28/11) – cargados en la tienda (ids 99-103)
Conejo con overol, chanchito con hoja, astronauta con nube, osito con portaobjetos y el de bandeja: todos $22.000 en la tienda, fotos sin fondo en assets/infantiles/ (generadas con rembg sobre las fotos de la dueña; script flyers_infantiles.py). Flyer: 2026-11-28_veladores_infantiles(.jpg/_estado.jpg), precio 'Cada uno $22.000'. Para sacar fondos: fotos con el producto solo, enfocado; si el producto es blanco, usar fondo oscuro. Pendiente: modelo astronauta en cápsula verde (foto con fondo claro, no salió el recorte) y precio de los veladores infantiles viejos (ids 91-98, 'Consultar precio') a confirmar con la dueña. Sugerido: historia mar 1/12 o vie 4/12 y regalo en semana 3-9/12.

## Velador panda y elefante $43.000 (28/11)
Tienda: panda (id 92) reemplazado por la foto nueva sin fondo, con luz azul retocada (la foto blanca queda como segunda imagen) y elefante (id 91): ambos $43.000. Flyer: 2026-11-28_veladores_figuras(.jpg/_estado.jpg) con 'Cada uno $43.000' (script flyers_panda_elefante.py, imágenes en assets/infantiles/). Pendiente de precio: capibaras, honguitos y conejito (ids 93, 94, 97, 98).

## Reprogramación (sáb 28/11) tras fotos nuevas de la dueña
Sáb 28/11 historia: veladores_infantiles_estado (publicada). Dom 29/11: nada en Instagram (recordar foto del local al estado).
Lun 30/11 feed: 2026-11-28_veladores_infantiles (regalo de Navidad, $22.000 c/u). Mar 1/12 historia: apliques_estado. Mié 2/12 historia: veladores_figuras_estado (panda/elefante $43.000). Jue 3/12 feed: veladores_figuras o deco_solares si la dueña confirma stock y pasa precios. Vie 4/12 historia: veladores_infantiles_estado o lamparas. Luces decorativas/navideñas: esperar fotos reales + precio + stock de la dueña antes de publicar.

## Guirnaldas navideñas (30/11) – material de la dueña (capturas de WhatsApp de Iris)
Precio de venta = costo x2 x1,21 redondeado a $100 (la dueña pidió 100% más IVA). Costo -> venta: estrellas 28 LED 5 m 220V $2.800 -> $6.800; flor de cerezo 28 LED 4 m 220V $2.800 -> $6.800; abejas 28 LED 5 m 220V $3.500 -> $8.500; bolitas 20 LED 3 m a pilas $1.800 -> $4.400; flores rosa 2 m a pila $2.400 -> $5.800; corazones rosa 20 luces a pilas $2.500 -> $6.100; árbol ramas flor LED 70 cm a pila $4.500 -> $10.900.
Pendiente: guirnalda 10 LED broche corazón/mariposa/estrella 2 m cálida (la captura no mostraba el precio; pedírselo a la dueña).
Flyers: 2026-11-30_guirnaldas(.jpg/_estado.jpg) y 2026-11-30_guirnaldas_pilas(.jpg/_estado.jpg). Script flyers_guirnaldas.py, fotos recortadas en assets/deco/g_*.png. Antes de publicar confirmar stock con la dueña.
TikTok (30/11): a la audiencia le gustan los videos personales de la dueña relacionados con la iluminación (ahí comentan); alternar con videos de producto. Un video distinto por día, de 7 a 15 s.

## Precios nuevos (30/11) y carga en la tienda
Broche corazón 10 LED 2 m: costo $2.990 -> venta $7.200; broche estrella: costo $2.800 -> venta $6.800 (mariposa: falta precio y foto). Cargadas en la tienda las 7 guirnaldas navideñas nuevas (ids 104-110, categoría Luces decorativas > Guirnaldas, el broche como un solo producto con los dos modelos); el árbol de ramas LED (id 33) ya existía y pasó a $10.900.
Velador honguitos (id 97) $21.540 y velador conejito (id 98) $39.900 (precios de venta dados por la dueña, ya en la tienda). Pendiente: capibaras (93, 94) están en $22.000 en la tienda, confirmar; flyer con honguitos y conejito.
La dueña ofreció un video del local: pedirlo vertical, 10 a 30 s, con luces prendidas, para TikTok.

## Registro de publicaciones (30/11)
Lun 30/11 feed publicado: 2026-11-28_veladores_figuras (panda/elefante $43.000), porque veladores_infantiles ya salió como historia el 28/11 (regla de no repetir en 3 días). Mié 2/12 historia: usar otro (p. ej. 2026-11-26_lamparas_escritorio_estado o plafones_estado); veladores_infantiles_estado puede ir el vie 4/12. Mar 1/12: apliques_estado. Sin comentarios en las últimas 24 h; mensajes directos de Instagram dan error de permisos.
Flyers (30/11): 2026-11-30_veladores_honguitos(.jpg/_estado.jpg) con honguito $21.540 y conejito LED $39.900 (fotos en assets/infantiles/honguitos.jpg y conejito_led.jpg); 2026-11-30_guirnaldas_pilas actualizado con el broche (corazón $7.200, estrella $6.800). Precio de honguito y conejito confirmado por la dueña. Script: flyers_guirnaldas.py.

## Video del local (30/11)
La dueña mandó un recorrido del local (vertical, 52 s). Armado: video_local.py -> 2026-11-30_recorrido_local.mp4 (38 s, 1080x1920, acelerado 1,5x, rótulos por sección, dirección, música instrumental sintetizada sin derechos y tarjeta final con WhatsApp y descuento en efectivo). Falta el horario comercial: en el video el cartel está ilegible; pedirle los horarios a la dueña para agregarlos. Para TikTok recomendarle cambiar la música por un sonido de la biblioteca comercial desde la app.
OJO (1/12): el mp4 terminado y el video original NO quedaron en el repo, así que no se pudo publicar. Regla: todo video o foto que mande la dueña y todo video terminado se suben SIEMPRE a este repo (originales en assets/originales/) en el mismo momento. Pedido a la dueña que lo reenvíe el 1/12; al recibirlo: regenerar con video_local.py, subir y publicar como reel en Instagram y en TikTok.
Horario del local (corregido por la dueña 1/12): lunes a viernes de 9:30 a 19 h, sábados de 10 a 13 h. Ya está en la tarjeta final del video del local; usarlo en flyers y publicaciones de Google, y los últimos días (21 a 24/12) avisar horarios.

## Cortinas y cascada (30/11) – precios de venta pasados por la dueña (captura de su WhatsApp a un cliente)
Los precios son de VENTA (no multiplicar). Cargados en la tienda (ids 111-115, Luces decorativas > Guirnaldas) con imágenes ilustrativas dibujadas por mí (cortinas_ilustraciones.py -> assets/deco/ilus_*.png): cortina LED 4 m x 0,60 m $23.000 (alimentación sin confirmar: preguntarle si es solar o 220 V); cortina solar 3x3 recargable $41.140; cortina solar 3x3 luces de alambre con ganchos 10 tiras $20.600; cortina 3x3 16 tiras interconectable 220 V $36.800; cascada 4 m interconectable 220 V $23.000. Ya existían y coinciden: cortina 3 m 100 LED $11.400 (id 69) y red/cortina 2x2 168 LED 220 V $18.400 (id 71). La cortina 3x3 de 12 tiras con efectos (id 70, $30.200) es otro producto. Ella dijo que tiene más opciones de guirnaldas solares lineales: pedirle la lista.
Tamaño de la tienda: la página está en el límite de 16 MB; para sumar productos comprimir las fotos (480 px, calidad ~60) o sacar imágenes pesadas.
Corrección (30/11): a la dueña no le gustaron las imágenes dibujadas ("parecen hechas por un robot"). Se sacaron de la tienda. No volver a usar ilustraciones generadas: usar solo fotos reales. En la tienda quedó la cortina 4 m x 0,60 m (id 111) con la foto real de cortina de tiras de assets/deco/cortina_lluvia.png y la 3x3 16 tiras (id 114) con assets/deco/cortina_3x3.png (fotos del proveedor Topluva, productos similares). Sin foto: cortina solar 3x3 recargable (112), solar 3x3 alambre con ganchos (113) y cascada 4 m (115). No se pudieron bajar fotos de otras páginas desde la sesión (WebFetch falla con imágenes): pedirle a la dueña fotos reales del proveedor o que las baje ella.

## Reglas de la dueña (30/11 noche)
- Todo lo que ella manda (fotos, precios, capturas) lo guardo en el repo/PLAN.md. Lo cargo en la tienda y armo flyers para redes (Instagram, TikTok, estado de WhatsApp, Google) cuando ella da el OK; yo se lo recuerdo y se lo pregunto, no espero a que ella se acuerde.
- Recordatorio programado mar 1/12 a las 18 h (Córdoba): fotos reales de cortina solar 3x3 recargable, cortina solar 3x3 con alambre y ganchos y cascada 4 m; datos pendientes (cortina 4 m x 0,60 solar o 220 V, voltaje de la 3x3 16 tiras, mariposa del broche, lista de guirnaldas solares lineales, capibaras).
- El video del local no va en la tienda (la tienda es de productos); sirve para TikTok, Instagram, estado de WhatsApp y Google.

## REORGANIZACIÓN DE INSTAGRAM (30/11) – objetivo: más ventas
Diagnóstico (Windsor, últimos 30 días): 594 seguidores, posts de feed llegan a 4-26 personas, reels a 18-142, 0 toques en el perfil, 0 comentarios. El mejor resultado fue un reel simple (10/11, luces para plantas, 142 de alcance). Los flyers con precio no traen alcance: sirven para convertir al que ya mira.
Nueva regla de contenido (reemplaza el calendario viejo desde el 1/12):
- Embudo: ALCANCE (reels cortos de 7-15 s con producto prendido, local, instalación, ambiente; hablan y muestran, no flyers) -> CONFIANZA (historias con el local, el equipo, clientes, antes/después) -> VENTA (flyer con precio, feed 2 veces por semana + historia con link de la tienda y WhatsApp).
- Semana tipo: Lun feed flyer producto estrella + historia. Mar historia encuesta/pregunta (ej. "¿cálida o fría?") para generar interacción. Mié reel (si hay video de la dueña, publicarlo; si no, armar uno con reel_build.py). Jue feed flyer. Vie historia "para el finde / para regalar". Sáb historia del local o consejo. Dom nada.
- Siempre cerrar cada post con UNA pregunta o llamado concreto (ej. "¿Cuál te gusta más? Escribinos por WhatsApp 351 349 8646") para generar comentarios y mensajes.
- Hashtags: 5 locales (#cordoba #cordobaargentina #iluminacioncordoba #cordobacapital #comprascordoba) + 5 de producto del post. Ubicación de Córdoba en cada post cuando se pueda.
- Productos prioritarios en diciembre: guirnaldas y luces navideñas, veladores de regalo, colgantes y plafones. Pagando en efectivo hay descuento (sin porcentaje).
- Mensurar cada lunes: alcance por post, comentarios, mensajes. Repetir el formato que más alcance dé y descartar el que no.
Lo que debe hacer la dueña a mano (la API no permite editarlo): (1) poner el link https://tinyurl.com/Dimeilumina en el perfil; (2) bio sugerida: "Iluminación y electricidad en Córdoba 💡 Colgantes, plafones, veladores y luces de Navidad | Asesoramiento a medidas | 📍 Recta Martinoli 8791 | 📲 Pedí por WhatsApp 351 349 8646 👇"; (3) botón de WhatsApp en el perfil; (4) destacadas: Productos, Navidad, Regalos, Local, Cómo comprar; (5) fijar 3 posts: colgantes, guirnaldas y regalos.
Material que pedirle a la dueña (concreto y corto, en cada notificación): videos verticales de 10-30 s con luces prendidas, del local y de ella mostrando productos; fotos de ambiente (producto instalado); stock confirmado de lo que se publica; precio de capibaras, honguitos y mariposa; contar cuando alguien compró "por Instagram" para medir.

## Metricool y cambios del 1/12
- La dueña me pidió (1/12) que organice y lleve todas las redes yo: Instagram, TikTok y estados de WhatsApp.
- Metricool (brand/blogId 8370508, zona America/Cordoba) tiene conectados Instagram (dime_iluminacion) y TikTok (dime_iluminacion.com). TikTok se publica con createScheduledPost (network tiktok; tiktokData.title es obligatorio; media = URL raw de este repo). Instagram sigue saliendo por Windsor como antes (también se puede por Metricool).
- TikTok programado: mar 1/12 20:13 h reel 2026-12-01_guirnaldas_led_musica.mp4 (guirnaldas de esferas $12.000, con música Jingle Bells sintetizada sin derechos). En Instagram ese reel ya salió el 27/11 (versión sin música): no repetir.
- Videos: siempre con música acorde (la dueña lo pidió). Música propia sintetizada sin derechos (script en la sesión: jingle de campanas); en Instagram, si la cuenta lo permite, usar audioConfiguration de Metricool.
- Estados de WhatsApp: no hay API. Plan: la dueña instala la app de escritorio de Claude en la PC del local, abre esta conversación y me da acceso (carpeta + computadora/Chrome) con WhatsApp Business abierto (escritorio o WhatsApp Web, que ya permite publicar estados). Hasta que eso esté, sigue el aviso diario para que lo suba ella.
- Cortinas (1/12): ya tienen fotos reales de Topluva en la tienda (archivos img/cortina-*.jpg del artifact): 112 solar 3x3 recargable (Topluva n.º 19), 113 alambre con ganchos 3x3 = carga solar Y USB (etiqueta "Solar y USB"), 115 cascada 4 m 220 V (Topluva n.º 14). 111 (4 m x 0,60) es directa 220 V. La tienda ya no suma fotos en base64 (está en el límite de 16 MB): las fotos nuevas van como archivos aparte con publish_files y se referencian por ruta relativa.
- Catálogo completo de cortinas de Topluva relevado el 1/12 (27 modelos + 4 de otras secciones): esperar a que la dueña diga cuáles publicar.
- Video del local (1/12): la dueña reenvió el video terminado; se corrigió la placa final con el horario nuevo -> 2026-12-01_recorrido_local.mp4. Programado: reel de Instagram mié 2/12 19:37 h y TikTok jue 3/12 20:07 h (Metricool). Versión para el estado de WhatsApp: el mismo mp4.
- Estado de WhatsApp mar 1/12: la dueña publicó a mano el video del local (2026-12-01_recorrido_local.mp4). Quiere que los estados los maneje yo desde esta conversación; las sesiones en la nube no pueden usar su PC (lo dice la app: 'Uso del navegador no disponible en sesiones en la nube'). Propuesta: tarea programada que requiera su computadora (Claude in Chrome + WhatsApp Web).
- (1/12) La PC de la CASA de la dueña NO sirve para controlarla: la app dice 'El procesador de esta computadora no es compatible' (falta SSE4.2). No proponer más tareas en esa PC. Va a probar con la PC del negocio; mientras tanto los estados siguen a mano (archivo listo cada día).

## Registro (1/12)
Mar 1/12 historia publicada: 2026-11-26_apliques_estado (Fiona/Aki/Neo). Sin comentarios en 24 h. Pendiente de publicar: 2026-11-30_veladores_honguitos (sugerido mié/vie).
- (1/12) Paola confirmó que HAY stock de honguitos ($21.540) y conejito LED ($39.900): publicar 2026-11-30_veladores_honguitos_estado mié 2/12 (historia) y el feed/ historia de regalo en la semana 3-9/12.

## Registro (2/12)
- Estado WhatsApp mié 2/12: 2026-11-30_veladores_honguitos_estado + 2026-11-30_guirnaldas_estado (stock de guirnaldas a confirmar por la dueña). TikTok 2/12: video nuevo 2026-12-02_veladores_honguitos_conejito.mp4 (12 s, música sintetizada; script video_honguitos_conejito.py), la dueña lo sube a mano. TikTok jue 3/12 20:07: recorrido del local (Metricool).
- Seguimiento TikTok (2/12): 38 seguidores, 0 ganados en 14 días, bio link 0 clics, vistas de perfil ~2 por día. Videos del 1/12: guirnaldas esferas 75 vistas/3,4 s promedio/8% completo; el de 14:56 86 vistas. Mejor del mes: 2/11 con 384 vistas. Único comentario histórico (16/11, celia.rotunno: "Bellas las dos") sin respuesta.
- (2/12) Paola ya había subido a su estado de WhatsApp las guirnaldas el 1/12 (2026-11-30_guirnaldas_estado, vigente hoy): NO repetirlas; el 2/12 va honguitos_estado + plafones_estado. Anotar siempre lo que ella dice que subió. TikTok desde 2/12: lo programo yo por Metricool (2/12 20:21 honguitos_conejito); el aviso diario de la mañana solo trae los estados de WhatsApp.

## Respuestas de la dueña (2/12)
- Cortina 3x3 de 16 tiras (id 114, $36.800): lo que figura en Topluva está bien; no hay más que confirmar de voltaje.
- Broche mariposa = mismo producto y mismo precio que el broche corazón ($7.200). No tiene la mariposa, solo los corazones: no pedir más foto ni precio de mariposa.
- Guirnaldas solares lineales: dijo que está ok, pero no pasó lista ni precios (queda por aclarar si hay algo para cargar).
- Capibaras (93 y 94): $22.000 confirmado.
- Pendiente: ok explícito para cargar en la tienda y armar flyers de cortinas (111-115) y cascada.
- (2/12) Guirnaldas solares lineales de la dueña: abeja, estrella, gotitas de cristal/pelotitas, mariposas, arroz. Ya están en el repo/flyer deco_solares con precio de venta: abejas solar 7 m $26.600, estrellas solar 5 m $14.500, gotas solar 5 m $16.500, arroz 10 m 220 V $8.700 (esa no es solar). En Topluva (luz-solar) hay además "750 Guirnalda 50 LED Bolita solar/USB recargable cálida 5 m" (en stock), gota grande 80 LED 10 m y estrella 80 LED 10 m (sin stock); no apareció mariposa solar. Topluva no muestra precios públicos: falta precio de venta de pelotitas y mariposas (pedirle a la dueña, foto real también).
- (2/12) La dueña SÍ tiene: pelotitas Topluva (bolita solar/USB 5 m), mariposas solares, gotas grandes y estrellas (cree que de 5 m, a corroborar). Dio ok para ir armando el flyer de guirnaldas solares lineales; pasa los precios después. Faltan: precios de venta de pelotitas, mariposas, gotas y estrellas (y largo real) + fotos reales de pelotitas y mariposas (sin foto no se arma; no usar dibujos). Con la foto armar flyer "Consultá precio" o con precio si ya lo pasó. Antes de publicar, stock.

## Registro (2/12 tarde)
- Mié 2/12 historia IG publicada: 2026-11-30_veladores_honguitos_estado (honguito $21.540 / conejito $39.900). Sin comentarios nuevos; DMs siguen con error de permisos. Reel del local programado 19:37 por Metricool. No repetir honguitos en historia hasta el 5/12.

## Registro (3/12)
- Estado WhatsApp jue 3/12 sugerido: deco_solares_estado + 2026-11-28_veladores_figuras_estado. TikTok 3/12: recorrido del local, Metricool 20:07 (ya programado).
- Seguimiento TikTok (3/12): honguitos/conejito (2/12) 70 vistas, 0 likes, 1,26 s promedio, 0% completo. Mejor del mes (ventana de 30 días de Windsor): 10/11 con 352 vistas. Guirnaldas esferas 1/12: 128 vistas, 3,24 s, 7,5% completo. 38 seguidores, 0 ganados en 14 días, bio link 0 clics. Comentario pendiente: celia.rotunno 16/11 "Bellas las dos".
- (3/12) Paola: en TikTok los videos donde aparece ella o Diego tienen más vistas. Priorizar videos con Paola o Diego mostrando productos y pedírselos seguido (10-15 s, luz prendida). Todo lo que le llega a Paola, incluido el resumen final de cada sesión, va en castellano.
- Jue 3/12 feed IG publicado (media 18091720232303840): 2026-12-03_guirnaldas_regalo (estrellas solar $14.500, gotas solar $16.500, abejas solar $26.600, arroz 10 m $8.700; script flyer_guirnaldas_regalo.py). Vertical: 2026-12-03_guirnaldas_regalo_estado.jpg. No repetir estas guirnaldas hasta el 7/12. Sin comentarios en 24 h; DMs siguen con error de permisos. Sugerido vie 4/12 historia: veladores_infantiles_estado.

## Registro (4/12)
- Estado WhatsApp vie 4/12 sugerido: 2026-11-28_veladores_infantiles_estado + 2026-11-30_guirnaldas_pilas_estado. TikTok 4/12: video nuevo 2026-12-04_veladores_infantiles.mp4 (12 s, 5 veladores a $22.000, música cajita sintetizada; script video_veladores_infantiles.py), sin nada programado en Metricool para hoy; sugerido 19 h. No repetir este video el 5 y 6/12.
- Seguimiento TikTok (4/12): recorrido del local (3/12, 38 s) 71 vistas, 1 like, 2,66 s promedio, 0% completo. Mejor de diciembre: guirnaldas esferas 1/12 147 vistas, 4,07 s. Mejor de la ventana de 30 días: 10/11 352 vistas. 38 seguidores, 0 ganados en 14 días, bio link 0 clics. Actividad de seguidores más alta 17-18 h y 1-2 h. Comentario pendiente: celia.rotunno 16/11 "Bellas las dos".
- Vie 4/12 historia IG publicada (media 18123524371959794): 2026-12-04_regalo_infantiles_estado ("Regalos para los más chicos", 5 veladores infantiles $22.000 c/u + tarjeta de descuento en efectivo; script flyer_regalo_infantiles.py). Feed 1080x1350: 2026-12-04_regalo_infantiles.jpg (sirve para lunes 7/12 si no hay otro). No repetir veladores infantiles hasta el 8/12. Sin comentarios en IG en 30 días; DMs siguen con error de permisos.
- (4/12) Foto real de la dueña: barbería Royalhood con barral de 1,70 m + cabezales para dicroica + lámparas LED vendidos por Dime (original y retocada en assets/originales/). Flyer "Así quedó": 2026-12-04_barberia_barral(.jpg/_estado.jpg), script flyer_barberia_barral.py, sin precio (la dueña no lo pasó). Historia IG publicada el 4/12. Propuesto: feed lunes 7/12. Fotos de trabajos de clientes = contenido de CONFIANZA: pedir más.
- (4/12) La dueña pidió música en los estados: armar los estados como video corto vertical (8-15 s) con música sintetizada sin derechos, no JPG suelto. Barbería: 2026-12-04_barberia_barral.mp4 (12 s, foto con zoom + flyer, base lo-fi 85 bpm; script video_barberia_barral.py). Sirve también para TikTok.
- (4/12) Así quedó CASA (fotos de Diego; la dueña confirmó que los dueños están de acuerdo): 2026-12-04_casa_asi_quedo(.jpg/_estado.jpg/.mp4), script flyer_casa_asi_quedo.py, fotos retocadas en assets/originales/2026-12-04_casa_*_retocada.jpg (capturas originales NO se suben: repo público). Sin nombres de producto ni precios. Propuesto feed lun 7/12 + destacada 'Así quedó'.
- (4/12) Así quedó APLIQUE (foto de una clienta, la dueña pidió usarla): 2026-12-04_aplique_cuadrado(.jpg/_estado.jpg/.mp4), script flyer_aplique_cuadrado.py, foto recortada sin nombre ni mensaje. Producto sin nombre ni precio: pedírselos a la dueña. La clienta preguntó si hay otro igual en negro: lo responde la dueña.
- (4/12) La dueña: el aplique se llama 'Aplique Cuadro'. Los flyers 'Así quedó' van SIN precio (regla de la dueña).

## Registro (5/12)
- TikTok sáb 5/12: 2026-12-04_barberia_barral.mp4 (12 s, "Así quedó" barbería, música lo-fi), nada programado en Metricool; la dueña lo sube a mano, sugerido 19-21 h. No repetir barbería en TikTok el 6 y 7/12. Próximos candidatos: casa_asi_quedo.mp4, aplique_cuadrado.mp4.
- Seguimiento TikTok (5/12): video veladores infantiles (4/12) todavía no aparece en Windsor (demora o no subido). Recorrido del local (3/12) 145 vistas, 2 likes, 2,98 s promedio, 0,6% completo. Mejor de diciembre: guirnaldas esferas 1/12 147 vistas, 4,05 s, 8,6% completo. Mejor de la ventana de 30 días: 10/11 352 vistas. 38 seguidores, 0 ganados en 14 días, bio link 0 clics, vistas de perfil 0-3 por día. Actividad de seguidores más alta (hora según Windsor) 0-2 h y 15-18 h. Comentario pendiente: celia.rotunno 16/11 "Bellas las dos". Windsor (prueba) no permite force_refresh.
- Sáb 5/12 historia IG publicada (media 18117847901026935): 2026-12-05_consejo_veladores_estado ("Consejo para regalar luz": Softy $44.900, Spicy $46.600, Indu $89.400, Petit $36.300 + descuento en efectivo; script flyer_consejo_veladores.py). Feed 1080x1350: 2026-12-05_consejo_veladores.jpg. No repetir veladores Candil hasta el 9/12. Sin comentarios en IG en 30 días; DMs siguen con error de permisos.
- (5/12) Video "Dime ilumina al Club Sportivo Bolívar" (reflectores LED 300 W, instalación Lusso Construcción): 2026-12-05_bolivar_iluminacion.mp4 (33,7 s, 1080x1920, música sintetizada + voz de Diego con subtítulos explicando las sombras; script video_bolivar.py; originales en assets/originales/bolivar/). Pedidos de la dueña aplicados: encestada en cámara lenta recortada SIN los perros (placa "Cada doble, bien iluminado"; el original con perros no se guarda en el repo), sin tomas con el balde/trapo en el parquet (foto cancha_iluminada.jpg NO usar: tiene el balde), audio del encendido ("dale ya") eliminado. Foto con la nena frente al club no se usó ni se subió al repo. Pendiente: OK de la dueña para publicar (reel IG + TikTok por Metricool).
- (5/12) La dueña: lunes 7/12 y martes 8/12 son feriado; el LUNES 7 el local abre de 10 a 13 h (del martes 8 no dijo horario: no publicar nada sobre el martes sin preguntarle). Flyer 2026-12-05_feriado_lunes7(.jpg/_estado.jpg), script flyer_feriado_7dic.py. Feed IG publicado sáb 5/12 (media 18408431887205552). Programado por Metricool: historia IG lun 7/12 08:47 (feriado_lunes7_estado) y reel IG + TikTok lun 7/12 19:43 (2026-12-05_bolivar_iluminacion.mp4; a la dueña le encantó el video).
- (5/12) La dueña pidió dejar el video en su PC para subirlo a sus estados de WhatsApp: desde la nube no se llega a su PC; se le pasó el archivo para descargar. Estados sugeridos: dom 6/12 video Bolívar; lun 7/12 temprano feriado_lunes7_estado.
- (5/12 23:10) A pedido de la dueña el video Bolívar se publicó esta noche (no el lunes): reel IG https://www.instagram.com/reel/Dglv-G2S6O4/ y TikTok https://www.tiktok.com/@dime_iluminacion.com/video/7716007590454512904. No repetirlo el lunes 7. Sigue programada la historia del feriado lun 7/12 08:47. La dueña sube el video a su estado de WhatsApp el sáb 5/12 a la noche.

## Registro (6/12)
- TikTok dom 6/12: 2026-12-04_casa_asi_quedo.mp4 (13 s, "Así quedó" casa, sin precios), nada programado en Metricool; la dueña lo sube a mano, sugerido 19 h. No repetirlo el 7 y 8/12. Próximo candidato: aplique_cuadrado.mp4. Pedido de nuevo video de Paola/Diego (10-15 s).
- Seguimiento TikTok (6/12): video del 5/12 (Bolívar, subido 23:10) todavía no aparece en Windsor (demora). Recorrido del local (3/12) 197 vistas, 4 likes, 3,25 s, 0,8% completo. Mejor de diciembre: guirnaldas esferas 1/12 148 vistas, 4,07 s, 8,6% completo. Mejor de la ventana de 30 días: 10/11 352 vistas. 39 seguidores (+1 desde el 4/12), bio link 0 clics, vistas de perfil 0-3 por día. Actividad más alta: 17-19 h y 0-3 h. Comentario pendiente: celia.rotunno 16/11 "Bellas las dos".
- Dom 6/12: sin publicación en IG (domingo). Sin comentarios en IG en 30 días; DMs siguen con error de permisos. Sugerido a la dueña: subir foto del local al estado de WhatsApp.

## Registro (7/12)
- TikTok lun 7/12 (feriado, local abre 10 a 13 h): 2026-12-04_aplique_cuadrado.mp4 (12 s, "Aplique Cuadro" así quedó, sin precio, música incluida), nada programado en Metricool; la dueña lo sube a mano, sugerido 19-20 h. No repetirlo el 8 y 9/12. Próximos candidatos: pedir video nuevo de Paola/Diego; si no hay, armar uno con reel_build.py (no repetir barbería ni casa hasta el 9/12).
- Seguimiento TikTok (7/12): video de ayer (casa_asi_quedo, 6/12) todavía no aparece en Windsor (demora o no subido). Bolívar (5/12 23:10) 158 vistas, 0 likes, 1,87 s promedio, 0% completo. Vistas diarias 5/12: 113, 4/12: 142, 3/12: 138, 2/12: 199. Mejor de diciembre: guirnaldas esferas 1/12 148 vistas, 4,15 s, 9% completo. Mejor de la ventana de 30 días: 10/11 352 vistas. 39 seguidores, 0 ganados netos en 14 días, bio link 0 clics, vistas de perfil 0-3 por día. Actividad más alta (últimos 7 días): 19 h, 17 h, 18 h y 0-2 h. Comentario pendiente: celia.rotunno 16/11 "Bellas las dos" (sin responder).
- Lun 7/12 feed IG publicado (media 17857596690697317): 2026-12-07_regalo_honguitos (honguito $21.540 / conejito LED $39.900; script flyer_honguitos_regalo.py). Vertical: 2026-12-07_regalo_honguitos_estado.jpg. Historia del feriado salió 08:47. No repetir honguito/conejito hasta el 11/12. Sin comentarios en IG en los posts de los últimos 29 días; DMs siguen con error de permisos.
- Medición lun 7/12 (alcance IG): reel Bolívar 242 (mejor), reel del local 37, feed guirnaldas 36, feed feriado 34; 0 comentarios.
- (7/12) Paola confirmó que HAY stock de la kermés solar 5 m ($67.800). Publicar jue 10/12 en feed (deco_kermes) y vie 11/12 como historia (deco_kermes_estado).

## Registro (8/12)
- TikTok mar 8/12: video nuevo 2026-12-08_kermes_solar.mp4 (11 s, kermés solar 5 m $67.800, stock confirmado 7/12, música sintetizada; script video_kermes.py), nada programado en Metricool; la dueña lo sube a mano, sugerido 19-20 h. No repetirlo el 9 y 10/12.
- Seguimiento TikTok (8/12): casa_asi_quedo (6/12) y aplique_cuadrado (7/12) no aparecen en Windsor (demora o no subidos: preguntar); tampoco veladores_infantiles (4/12) ni barbería (5/12), quedan de reserva. Último visible: Bolívar 159 vistas, 0 likes, 1,85 s, 0% completo. Vistas 6/12: 143 (7/12 todavía sin datos). Mejor de diciembre en vistas: recorrido del local 198 (3,25 s); en atención: guirnaldas esferas 148 vistas, 4,15 s, 9% completo. Mejor de la ventana de 30 días: 10/11 352 vistas. 39 seguidores (37 el 24/11), bio link 0 clics, vistas de perfil 0-3 por día. Comentario pendiente: celia.rotunno 16/11 "Bellas las dos".
- (8/12) Paola: HOY martes 8 el local está cerrado. Historia IG publicada ~12 h (media 18095732516204706): 2026-12-08_cerrado_martes8_estado ('mañana miércoles de 9:30 a 19 h'). No invitar a pasar por el local hoy.
- (8/12) Paola mandó 3 videos de Diego arreglando un arbolito de Navidad antiguo de una clienta (lámparas 12 V). Video armado: 2026-12-08_arbolito_antiguo.mp4 (20 s, sin audio original, música propia; script video_arbolito.py; originales sin audio en assets/originales/arbolito/). PENDIENTE: OK de Paola para publicarlo (sugerido reel IG + TikTok mié 9/12).
- Mar 8/12 (18:40) historia encuesta IG publicada (media 17909217096354123): 2026-12-08_panda_o_elefante_estado (panda y elefante $43.000 c/u; script flyer_panda_o_elefante.py). Feed 1080x1350: 2026-12-08_panda_o_elefante.jpg. No repetir panda/elefante hasta el 12/12. Sin flyers de la PC; sin comentarios en IG; DMs sin permiso (Windsor).
