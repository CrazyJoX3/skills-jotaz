---
name: "editar-video-clientes"
description: Edita vídeos de otras personas o clientes (una inmobiliaria, una promoción, un agente, un comercio o cualquier cliente) con el estilo y la marca DE ESE CLIENTE. Usar cuando el usuario pida editar un vídeo de un cliente o de su propio negocio.
---

# Editar vídeos de clientes

Editar vídeo grabado a cámara (reels, vídeos de web, testimonios, tutoriales) para terceros: clientes del usuario, colaboraciones o encargos. Cada cliente tiene **su** estilo y **su** marca. Parte de la idea de `video-editing` (ECC): la IA no genera el vídeo, comprime, estructura y aumenta material real.

## Barrera entre marcas (obligatoria)
Cada vídeo lleva **solo** la marca de su cliente: sus colores, fuentes, logo, datos de contacto y recursos. Nunca se mezcla con la marca propia del usuario ni con la de otro cliente, ni siquiera como valor por defecto. Si se reaprovecha código o plantillas de otro proyecto, se quitan primero todos los valores de marca y se ponen los del cliente.

Si el usuario pide "hazlo como los míos", pregunta qué rasgos concretos quiere (ritmo, tipo de subtítulo, cambios de plano) y aplícalos con los colores, fuentes y logo del cliente.

## Paso 1: la ficha de estilo del cliente
Busca primero si ya existe una ficha guardada: documento "Ficha de vídeo – {Cliente}" (en Docs, Notion o en los documentos del proyecto). Si existe, úsala. Si no, créala con la plantilla de [references/ficha-estilo-cliente.md](references/ficha-estilo-cliente.md), preguntando al usuario solo lo que falte (una ronda corta, no un interrogatorio). Si el cliente tiene brandbook (`descubrimiento-marca`) o perfil de voz (`voz-de-marca`), sácalo de ahí.

Mínimo imprescindible antes de editar:
1. **Brutos** ya recortados por el usuario y **≤400 MB por archivo** (límite de transferencia). Si son muchos gigas de tomas, que elija o exporte.
2. **Dónde se va a publicar** (Instagram/TikTok 9:16, feed 4:5, web, YouTube 16:9) y si va a ir en **anuncios pagados** (cambia qué música se puede usar).
3. **Marca del cliente**: colores, fuente y logo (archivo). Si no tiene, propón un estilo neutro (ver abajo).
4. **Estilo de subtítulos**: transcripción completa, solo palabras clave o sin subtítulos.
5. **Referencias**: 1–3 vídeos que le gusten al cliente (enlace o archivo), si las hay.
6. **Datos para rótulos y cierre**: nombre bien escrito, cargo, web, teléfono o CTA del **cliente**.
7. ¿Se grabó en exteriores o con ruido? (decide la limpieza de voz).

Si el usuario no pide aprobar un plan antes, edita directamente y corrige sobre la v1.

## Estilo neutro por defecto (cliente sin marca ni preferencias)
Limpio y legible, sin firmas de estilo de nadie:
- subtítulos blancos con borde negro fino, fuente sans legible (p. ej. Inter o Montserrat SemiBold), 2 líneas máx., en el tercio inferior sin tapar la boca
- cortes de silencios y muletillas, ritmo natural
- sin emojis ni efectos salvo que el cliente los pida
- cierre con logo y CTA del cliente si los ha dado

Antes del render completo, enseña 2–3 fotogramas de prueba para que el usuario apruebe el estilo.

## Flujo
1. **Preparar el entorno**: ver [references/setup-tecnico.md](references/setup-tecnico.md) (transcripción, fuentes, limpieza de ruido, recetas de FFmpeg).
2. **Traer los archivos** del ordenador del usuario con las herramientas del dispositivo (≤400 MB por archivo, ≤500 MB por llamada; si hay timeout, de uno en uno) o desde los adjuntos.
3. **Transcribir** con tiempos por palabra; dar a Whisper como `initial_prompt` los nombres propios del cliente. Corregir nombres y marcas.
4. **Montar el guion**: elegir la mejor versión de cada bloque entre tomas (frases completas, sin muletillas), cortar en fronteras de palabra (+0,12 s antes, +0,2 s después). Lo que más le importa al espectador, primero; gancho en los 2 primeros segundos en redes. Leer la transcripción entera buscando **arranques en falso** ("vale, empiezo…") y **frases repetidas** porque se equivocó y volvió a empezar: quitar la primera versión y dejar la última, que suele ser la buena.
5. **Encuadre**: reencuadrar al formato de destino centrando a la persona (detectar la cabeza en un fotograma si hace falta).
6. **Capas** según la ficha: subtítulos, rótulos, logo, recursos del cliente (B-roll, fotos), cierre.
   **Recursos animados** (si ayudan a entender algo): gráfico, formas minimalistas, monigotes o ruta con la skill `recursos-animados`, siempre con los colores, la letra y el logo **del cliente** (de su ficha). Desmontaje de producto o explicativo 3D, vía `lemo-opuscar`. Van a pantalla completa mientras sigue la voz, uno cada 20-30 s como mucho, y duran lo que la frase que explican. Receta para insertarlos en [references/setup-tecnico.md](references/setup-tecnico.md).
7. **Zoom en frases clave** (si la ficha no dice lo contrario): empuje suave hacia la cara (≈10 %) en **1 o 2 frases** por vídeo, 3 como mucho en vídeos largos: la idea principal, una cifra, la frase que más pega o la llamada a la acción. Entra en 0,6 s, aguanta mientras dura la frase y sale en 0,6 s. Frases de 2-6 palabras tal como salen en la transcripción; si el usuario o el cliente dicen cuáles, esas. Receta en [references/setup-tecnico.md](references/setup-tecnico.md). Más zooms no es mejor: cansan.
8. **Audio**: voz a **-14 LUFS** (estándar de redes); limpieza de ruido con RNNoise solo si hay ruido de fondo (ver setup). Primera versión **sin música**.
9. **Previsualizar** fotogramas clave antes del render completo: caras tapadas, textos que se salen, solapes, y el punto más cerrado de cada zoom de frase clave (que no corte la cabeza ni los subtítulos).
10. **Render**, comprobar con una hoja de contactos (1 fotograma por segundo) y medir el volumen con `ebur128`.
11. **Entregar** la v1 con SendUserFile y, si el usuario quiere, guardarla en su carpeta. Nunca sobrescribir una versión anterior: guardar como `-v2`, `-v3`… para poder comparar. En el mismo mensaje: qué se ha quitado además de los silencios, en qué frases va el zoom, si se aplicó limpieza de ruido, y preguntar si quiere música.
12. **Música**: proponer 3–4 opciones con licencia comprobada que encajen con el tono (Pixabay vale para todo, anuncios incluidos; NCS solo para publicaciones orgánicas con crédito en el texto; nunca música comercial). Si va en anuncios o en la web del cliente, solo Pixabay o licencias equivalentes. Añadirla bajo la voz (≈ -31 LUFS, con *ducking*) y rehacer solo el audio, sin repetir el render de imagen.
13. **Iterar** con el feedback del usuario con minuto exacto.

## Después de cada proyecto
Añade a la ficha del cliente lo que se decidió (estilo aprobado, correcciones, música elegida, fallos que no repetir), para que el siguiente vídeo de ese cliente salga a la primera.

## Errores a evitar
- Mezclar la marca de un cliente con la de otro o con la del propio usuario.
- Editar sin saber dónde se publica (formato y música dependen de ello).
- Usar música sin comprobar la licencia para el uso concreto (orgánico vs anuncios vs web).
- Renderizar el vídeo entero sin haber aprobado antes el estilo con fotogramas de prueba.
- Subir el volumen de la voz sin medirlo después.
