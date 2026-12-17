---
name: recursos-animados
description: "Crea clips animados cortos (MP4) para meter en vídeos o publicar solos: gráfico animado, gráficos minimalistas, monigotes, ruta en mapa, desmontaje de producto y explicativo 3D \"¿qué pasaría si…?\". Usar para /graph, /minimal-graphics, /stick-figure, /map-route, /breakdown, /ZachDFilms o \"anímame esto\"."
---

# Recursos animados para vídeos

Seis tipos de recurso, con los colores y la letra de quien sale en el vídeo (el propio usuario o su cliente). Se usan sobre todo **dentro de un vídeo editado** (a pantalla completa mientras sigue la voz) y también como pieza suelta para redes.

| Pide… | Tipo | Cómo se hace |
|---|---|---|
| `/graph`, "gráfico animado", "mis números" | **grafico** | Motor propio (`scripts/animar.py`). Barras o línea que se construyen solas, con la cifra contando. |
| `/minimal-graphics`, "explícalo con formas" | **minimal** | Motor propio. Escenas con puntos que se juntan, anillo, flecha, check o cifra que cuenta, más una frase. |
| `/stick-figure`, "con monigotes" | **monigotes** | Motor propio. 1-2 monigotes con acciones (anda, salta, brazos, piensa) y bocadillos. |
| `/map-route`, "ruta entre dos sitios" | **ruta** | Motor propio. Mapa **estilizado** (no geográfico real) con puntos con nombre y ruta que se dibuja. Para un mapa real o satélite → `lemo-opuscar`, estilo *Satellite Briefing*. |
| `/breakdown`, "desmonta el producto" | desmontaje | Skill `lemo-opuscar`, estilo *Exploded Teardown* (despiece). Necesita fotos o modelo del producto. |
| `/ZachDFilms`, "¿qué pasaría si…?" en 3D | explicativo 3D | Skill `lemo-opuscar`: ayudar a elegir el estilo que mejor encaje. Si el estilo lleva ✦, necesita un generador de imágenes que ponga el usuario; avísalo antes. Si no hay, proponer hacerlo con **minimal** o **monigotes**. |

## Antes de empezar (una sola ronda de preguntas, solo lo que falte)
1. **¿Para quién?** El propio usuario o un cliente: decide la marca (ver abajo). Nunca mezclar.
2. **Qué tiene que contar**, en una frase, y los **datos reales** (cifras, nombres de sitios). No inventes cifras: si faltan, deja la receta con huecos y pregunta.
3. **Formato**: si va dentro de un vídeo, el del vídeo (4:5 web, 9:16 reels); si va suelto, 9:16 por defecto.
4. **Duración aproximada**: dentro de un vídeo, lo que dura la frase que lo acompaña (3-8 s suele bastar).

## Marca
La receta lleva un bloque `marca`. Valores por persona:
- **Marca del usuario**: la primera vez pregunta sus colores (fondo, texto, un acento), su letra y su logo, y guárdalos en un documento "Marca – {Nombre}" para no volver a preguntar. Letra por defecto: Inter Bold.
- **Cliente**: colores, letra y logo de su ficha (`editar-video-clientes`) o de su marca. Si no tiene, estilo neutro: fondo casi negro, texto blanco, un único acento.

## Flujo
1. Escribe la receta en un `.json` (formato en [references/recetas.md](references/recetas.md)).
2. **Previsualiza**: `python3 <carpeta de la skill>/scripts/animar.py receta.json salida.mp4 --preview` → 4 PNG. Míralos (que el texto no se salga, que se lea, que los colores sean los de la marca).
3. **Renderiza**: el mismo comando sin `--preview`. Tarda más o menos lo que dura el clip. Sale MP4 H.264 a 30 fps, con pista de audio muda (para que se pueda concatenar sin problemas).
4. Entrega con SendUserFile, o pásalo a la skill de edición si va dentro de un vídeo.

Necesita Python 3 con numpy y Pillow, y ffmpeg. Si falta algo, instálalo (`pip install --break-system-packages numpy pillow`).

## Dentro de un vídeo editado
- Se mete **a pantalla completa mientras sigue la voz**, igual que un B-roll: la voz no se corta.
- **Uno cada 20-30 s como mucho**. Solo cuando ayuda a entender algo (una cifra, una comparación, un proceso, un recorrido), no de relleno.
- Que el clip empiece en la frase que lo explica y acabe cuando la frase acaba. Ajusta `duracion_total` en la receta a esa duración.
- Para entrar y salir, usa la transición del vídeo (por ejemplo whip, flash o punch).

## Reglas
- Textos cortos: 2-6 palabras por escena. Si hace falta más, divide en dos escenas.
- Cifras siempre reales y en formato español (5,1 €, 2.000 €).
- En monigotes, nada que ridiculice a clientes reales: el monigote es "un cliente cualquiera".
- El mapa del modo **ruta** es ilustrativo: no lo presentes como un mapa real con distancias exactas.
