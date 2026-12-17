# Setup técnico y recetas

Lo técnico es común a cualquier vídeo; lo de marca sale siempre de la ficha del cliente.

## Preparar el entorno (una vez por sesión)
- Paquetes: `pip install --break-system-packages faster-whisper "rembg[cpu]" fonttools brotli`
- **Modelo de transcripción** (HuggingFace está bloqueado desde aquí): descargar con `npm pack` (sin ejecutar scripts) los paquetes `@skillninja/shortmovie-telop-model-p0` a `-p3` en un directorio aislado; concatenar `model.bin.part0..3` en `/home/claude/models/whisper-small-ct2/model.bin` y copiar `tokenizer.json`, `vocabulary.json`, `config.json` y `preprocessor_config.json`. Verificar el sha256 con `model.sha256`. Pasar el audio a faster-whisper como array numpy (16 kHz mono float32), no como ruta. Usar `word_timestamps=True` y un `initial_prompt` con los nombres propios del cliente.
- **Fuentes del cliente**: si es de Google Fonts, `npm pack @fontsource/<fuente>` y convertir woff2 → ttf con fontTools a `/home/claude/fonts/`. Si es una fuente propia del cliente, pedirle el archivo TTF/OTF al usuario.
- **Limpieza de ruido (RNNoise)**: `mkdir -p /home/claude/models/rnnoise && curl -sSL -o /home/claude/models/rnnoise/std.rnnn https://raw.githubusercontent.com/richardpl/arnndn-models/master/std.rnnn`. El archivo debe empezar por "rnnoise-nu model file". **No instalar `deepfilternet`**: rebaja numpy a 1.x, rompe rembg y librosa, y su modelo no se puede descargar desde aquí.

## Lecciones ya aprendidas
- RNNoise (`arnndn`, mezcla ≈0,9) baja mucho el tráfico y los ruidos constantes sin bajar la voz; la gente hablando de fondo la reduce pero no la elimina. `afftdn` apenas mejora y `noisereduce` baja también la voz: no usarlos.
- Decidir la limpieza midiendo la separación voz/ruido: si es menor de ~22 dB o se grabó en exteriores, aplicar RNNoise antes de comprimir y subir el volumen. En interiores limpios, no tocar.
- El recorte de persona con rembg (`u2net_human_seg`) va bien sin croma; suavizar la máscara entre fotogramas (0,55/0,45) para que no parpadee.
- Canva solo deja descargar miniaturas desde este entorno: para imágenes, usar material real del cliente.
- Cuando la persona habla bajo: compresión + subida en dos pasos hasta -14 LUFS, y medir después.

## Recetas de FFmpeg

```bash
# Cortar un fragmento (re-codificando para cortes exactos)
ffmpeg -i bruto.mp4 -ss 00:01:12.30 -to 00:01:18.90 -c:v libx264 -preset veryfast -crf 18 -c:a aac seg_01.mp4

# Concatenar fragmentos
for f in segs/*.mp4; do echo "file '$f'"; done > lista.txt
ffmpeg -f concat -safe 0 -i lista.txt -c copy montado.mp4

# Extraer audio para transcribir
ffmpeg -i bruto.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio.wav

# Detectar silencios (para quitar pausas > 0,42 s dejando ~0,2 s)
ffmpeg -i bruto.mp4 -af silencedetect=noise=-30dB:d=0.42 -f null - 2>&1 | grep silence

# Limpieza de voz con RNNoise
ffmpeg -i in.wav -af "arnndn=m=/home/claude/models/rnnoise/std.rnnn:mix=0.9" limpio.wav

# Normalizar la voz a -14 LUFS (dos pasadas: medir y aplicar)
ffmpeg -i voz.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
ffmpeg -i voz.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=..:measured_TP=..:measured_LRA=..:measured_thresh=..:offset=..:linear=true voz_14.wav

# Comprobar el volumen final
ffmpeg -i final.mp4 -af ebur128 -f null - 2>&1 | tail -12

# Reencuadrar 16:9 → 9:16 centrado (ajustar x para centrar en la cabeza)
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920" vertical.mp4

# Reencuadrar 16:9 → 4:5
ffmpeg -i in.mp4 -vf "crop=ih*4/5:ih:(iw-ih*4/5)/2:0,scale=1080:1350" feed.mp4

# Subtítulos quemados desde un .ass generado a partir de la transcripción
ffmpeg -i montado.mp4 -vf "ass=subs.ass:fontsdir=/home/claude/fonts" -c:v libx264 -preset veryfast -crf 18 -c:a copy subtitulado.mp4

# Zoom suave en frases clave (≈10 %, entra 0,6 s, aguanta, sale 0,6 s). Tiempos en segundos del vídeo YA montado.
# Una frase de 12,4 a 15,1 s y otra de 31,0 a 33,2 s (fps = los del vídeo; s = su resolución):
#   z='1+0.10*clip(min((on/30-12.4)/0.6,(15.1-on/30)/0.6),0,1)+0.10*clip(min((on/30-31.0)/0.6,(33.2-on/30)/0.6),0,1)'
ffmpeg -i montado.mp4 -vf "zoompan=z='<expresión de arriba>':d=1:x='iw/2-(iw/zoom/2)':y='ih*0.35-(ih/zoom/2)':s=1080x1920:fps=30" -c:v libx264 -preset veryfast -crf 18 -c:a copy zoom.mp4
# y='ih*0.35-…' acerca hacia la cara (tercio superior), no al centro del cuadro. Si las capas se generan con Python
# fotograma a fotograma, aplicar el mismo zoom al fotograma de cámara ANTES de pintar subtítulos y rótulos,
# para que el texto no se agrande con el zoom.

# Insertar un recurso animado (de la skill recursos-animados) a pantalla completa de 12,4 a 17,0 s,
# manteniendo la voz del vídeo. El clip debe tener el mismo tamaño que el vídeo.
ffmpeg -i montado.mp4 -i grafico.mp4 -filter_complex "[1:v]setpts=PTS-STARTPTS+12.4/TB[a];[0:v][a]overlay=enable='between(t,12.4,17.0)':eof_action=pass[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 18 -c:a copy con_recurso.mp4

# Hoja de contactos (1 fotograma por segundo) para revisar
ffmpeg -i final.mp4 -vf "fps=1,scale=270:-1,tile=8x6" -frames:v 1 contactos.jpg

# Detectar cambios de escena
ffmpeg -i in.mp4 -vf "select='gt(scene,0.3)',showinfo" -vsync vfr -f null - 2>&1 | grep showinfo
```

Para subtítulos con animación, recursos detrás de la persona o pantallas con texto, generar las capas con Python (PIL + numpy) fotograma a fotograma y componer con FFmpeg, siempre con los colores y fuentes de la ficha del cliente.

## Formatos por plataforma

| Plataforma | Formato | Resolución |
|---|---|---|
| Reels / TikTok / Shorts | 9:16 | 1080×1920 |
| Feed Instagram / Facebook, web (móvil y PC) | 4:5 | 1080×1350 |
| YouTube / web horizontal | 16:9 | 1920×1080 |
| Cuadrado | 1:1 | 1080×1080 |
