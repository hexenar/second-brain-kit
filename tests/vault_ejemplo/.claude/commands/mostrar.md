---
description: Enseña en una página HTML cómo va el trabajo, un boceto con variantes o una explicación, con el lenguaje de DESIGN.md
argument-hint: "[avance | boceto <qué> | explica <página o tema>]"
---

# MOSTRAR: $ARGUMENTS

Hace una página para mirar, en vez de un texto largo en el chat. No es una operación de la wiki: no crea páginas en `wiki/` ni se registra en el log.
Cuadrante: **Exploratorio** · define: humano · actúa: IA · aprende: humano (mira, elige y corrige)

Origen de la idea: Boris Cherny le pide a Claude artifacts y videos que explican el código y los sistemas complejos, y ha empezado a guardar los principios de diseño en el repositorio, en `docs/DESIGN.md` (consejos 11 y 8 de su hilo del 23-dic-2026, https://x.com/bcherny/status/2135821781680509089). Los modos `avance` y `boceto` los añade este kit.

## 0. Elegir el modo

| Modo | Cuándo | Qué lleva |
|---|---|---|
| `avance` (por defecto) | Trabajo largo, o al volver después de un rato | Qué se pidió · hecho · en curso · falta · **qué necesita tu decisión** · resultado del lint |
| `boceto <qué>` | Antes de construir algo que se va a ver o que cambia mucho la wiki | 2 o 3 variantes lado a lado, con qué gana y qué pierde cada una |
| `explica <página o tema>` | Un tema que cuesta entender leyendo | Lo esencial arriba, un dibujo o tabla que lo muestre y el detalle plegado |

## 1. Reunir los datos

- Lee `DESIGN.md` completo. Si no existe, dilo y ofrece `/estilo`.
- `avance`: lo hecho sale de `wiki/log.md`, de los archivos en disco y de `python3 scripts/lint.py . --json`, no de la memoria. Lo que no se comprobó se marca «sin comprobar».
- `explica`: solo lo que dice la wiki, con su cita `(raw/...)` (regla MAESTRO 10).
- `boceto`: los datos de relleno se rotulan «ejemplo».

## 2. Dibujar

- Un solo archivo HTML: `vistas/AAAA-MM-DD-<nombre>.html`, en kebab-case sin acentos. Si ya hay una vista del mismo asunto, actualízala en vez de crear otra.
- Copia el bloque `:root` de `DESIGN.md` y usa solo sus variables. Nada de internet: ni letras, ni imágenes, ni scripts.
- Cumple la lista «Antes de enseñar» de `DESIGN.md`.

## 3. Revisar y enseñar

```bash
python3 scripts/lint.py .
```

- Corrige `vista_con_red`, `vista_color_suelto` y `contraste_bajo` antes de enseñar.
- Da la ruta del archivo. Si tu entorno puede publicar artifacts, ofrécelo: **publicar saca el contenido de la máquina, así que espera el OK**.
- En `explica`, antes de enseñarla, pide a un subagente nuevo que la lea como quien no conoce el tema: qué entendió, qué palabra salió sin explicarse y dónde se perdió. Corrige eso. Si no puedes lanzar uno, dilo.
- Entrega con una tabla corta, «Decisión · Otras opciones · Por qué», de lo que decidiste y no venía en el pedido (6 renglones como máximo), y una línea con lo que no se comprobó. Va en el chat, no en la página.
- Termina con una sola pregunta: qué cambiar o qué variante sigue.

## 4. Después

- Una vista es una copia para mirar: la verdad sigue en `wiki/`. Nunca se cita como fuente y se puede borrar.
- Si la corrección del usuario vale para todas las vistas, propón escribirla en `DESIGN.md` (como diff).
