# Recetas (JSON) para animar.py

Campos comunes:
- `tipo`: `grafico` | `minimal` | `monigotes` | `ruta`
- `formato`: `9:16` (1080×1920, por defecto) | `4:5` (1080×1350) | `16:9` | `1:1`
- `marca`: `fondo`, `fondo2` (opcional, degradado), `texto`, `suave`, `acento`, `acento2`, `fuente` (ruta a .ttf/.otf)
- `logo` (opcional): ruta a un PNG; va abajo a la izquierda
- `duracion_total` (opcional): fuerza la duración en segundos (útil para encajar con una frase del vídeo)
- `cola` (opcional, 0,6 s por defecto): segundos quietos al final

## grafico
```json
{"tipo": "grafico", "estilo": "barras", "formato": "9:16",
 "titulo": "Alumnos nuevos al mes", "unidad": "",
 "datos": [{"etiqueta": "Sep", "valor": 3}, {"etiqueta": "Oct", "valor": 5}, {"etiqueta": "Dic", "valor": 9}],
 "destacar": "Dic",
 "conclusion": "x2 desde que respondemos en menos de 24 h",
 "marca": {"fondo": "#0b1220", "texto": "#ffffff", "suave": "#94a3b8", "acento": "#f5b22a"}}
```
- `estilo`: `barras` o `linea`. `unidad`: por ejemplo `" €"` o `" %"`.
- `destacar` (índice o etiqueta): esa barra va en el color de acento y el resto en gris. Sin él, todas en acento.
- Hasta 6-7 datos en 9:16; más no se leen.

## minimal
```json
{"tipo": "minimal", "por_escena": 2.4,
 "escenas": [
   {"forma": "puntos", "texto": "Tienes clientes sueltos"},
   {"forma": "circulo", "texto": "Necesitas un sistema"},
   {"forma": "numero", "valor": 2000, "unidad": " €", "texto": "al mes, de forma estable"},
   {"forma": "check", "texto": "Eso lo hacemos nosotros"}]}
```
Formas: `puntos` (se juntan en un círculo), `circulo` (anillo que se dibuja), `flecha`, `check`, `numero` (cuenta hasta `valor`).

## monigotes
```json
{"tipo": "monigotes", "por_escena": 3.0,
 "escenas": [
   {"texto": "Te escribe un cliente a las 23:00", "accion": "anda"},
   {"texto": "Y tú respondes a los 3 días", "accion": "brazos", "dice": "¿Hola? ¿Seguís ahí?",
    "accion2": "quieto", "dice2": "Perdón, ¡se me pasó!"},
   {"texto": "Resultado", "accion": "piensa", "dice": "Mejor me voy a otro sitio…", "piensa": true}]}
```
- `texto`: rótulo arriba (color de acento). `dice`: bocadillo del primer monigote; `piensa: true` lo convierte en nube de pensamiento.
- Con `accion2` o `dice2` aparece un segundo monigote (en `acento2`).
- Acciones: `quieto`, `anda` (si va solo, cruza la pantalla), `salta`, `brazos` (brazos arriba), `piensa`.

## ruta
```json
{"tipo": "ruta", "titulo": "De Málaga a tu negocio", "por_tramo": 2.0,
 "puntos": [{"nombre": "Málaga", "x": 0.25, "y": 0.62},
            {"nombre": "Benalmádena", "x": 0.62, "y": 0.45},
            {"nombre": "Marbella", "x": 0.40, "y": 0.28}],
 "dato": "3 ciudades · 1 sistema"}
```
- `x` e `y` en proporción del cuadro (0 = izquierda/arriba, 1 = derecha/abajo). Coloca los puntos respetando más o menos la posición real (norte arriba), sin pegarlos a los bordes (entre 0,15 y 0,85).
- Mapa estilizado con trama de puntos: ilustrativo, no geográfico.
