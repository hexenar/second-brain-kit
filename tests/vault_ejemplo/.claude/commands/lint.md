---
description: Revisa la salud de la wiki (lint programático + revisión a juicio) y propone arreglos como diff
argument-hint: "[foco opcional: página o tema]"
---

# LINT

Operación declarada: **LINT**. Sigue `CLAUDE.md` en todo.
Cuadrante: **Rutina** · define, actúa y aprende: el script (`scripts/lint.py`); el humano revisa si sale ROJO

Foco indicado por el usuario (puede estar vacío): $ARGUMENTS
El lint programático corre siempre sobre toda la wiki; el foco solo prioriza la revisión a juicio.

## 1. Lint programático

```bash
python3 scripts/lint.py .
python3 scripts/lint.py . --json     # si necesitas procesar la lista de fallos
```

Primera línea: `LINT: VERDE (0 fallos)` o `LINT: ROJO (N fallos)`. Exit 0 = verde, 1 = rojo, 2 = error al correrlo.

## 2. Interpretar cada fallo

Para cada fallo: explica qué significa en esa página y **propón el arreglo como diff**. No apliques nada sin OK.

| Tipo | Arreglo habitual |
|---|---|
| `frontmatter` | Completar o corregir el campo indicado (formato en `CLAUDE.md`). |
| `categoria` | Usar una categoría de `CATEGORIAS`; si de verdad hace falta otra, proponer el cambio en `scripts/lint.py` como decisión aparte. |
| `enlace_roto` | Corregir el nombre, o convertirlo en `[[pendiente:x]]` si la página aún no existe. |
| `huerfana` | Enlazarla desde las páginas con relación real (y recíproco); si no tiene ninguna, preguntar si se archiva. |
| `no_reciproco` | Añadir el enlace de vuelta en la página destino (o quitar el de ida si la relación no era real). |
| `caducada` | Revisar el contenido contra sus fuentes; actualizar `fecha` y `caducidad` (y `confianza` si cambia). |
| `index_falta` / `index_sobra` | Añadir la página al índice / quitar o corregir la línea del índice. |
| `raw_modificado` | **Nunca** se arregla editando `raw/` ni el hash. Preguntar al usuario: restaurar el original, o tratar la versión nueva como fuente nueva (otro nombre con fecha) e ingerirla. |
| `raw_desaparecido` | Preguntar al usuario: restaurar el archivo, o archivar las páginas que dependían de él. |
| `fuente_inexistente` | Corregir la ruta en `fuentes`, o preguntar por el archivo que falta. |

Los **avisos** (`raw_sin_hash`) indican fuentes en `raw/` que aún no se han ingerido: lístalas como candidatas a `/ingest`.
El aviso `comando_sin_cuadrante` señala un comando de `.claude/commands/` sin su línea `Cuadrante:` (regla MAESTRO 11): propón añadirla como diff.
Los avisos de forma se arreglan como cualquier fallo, con diff y OK: `sin_paso_esceptico` (añadir la sección a la página de fuente), `sin_confianza_final` (añadir la última línea `**Confianza:** X — motivo`), `confianza_alta_fuente_unica` (bajar la confianza, sumar una segunda fuente o dejar escrito el intento de refutación) y `nombre_no_kebab` (proponer el nombre correcto; renombrar una página es decisión del usuario, y hay que actualizar sus enlaces). `raw_sin_fecha`: pide al usuario que renombre la fuente **antes** de ingerirla; tú no tocas `raw/`.
Los avisos de texto: `pendiente_promovible` (la página ya existe: si la relación está verificada, proponer el enlace normal y su recíproco), `seccion_inexistente` (corregir el nombre de la sección o quitar el `#…`) y `tabla_descuadrada` (una fila con más o menos celdas que su encabezado: suele ser una barra `|` sin escapar o una celda perdida; compara la fila con la fuente antes de arreglarla).
El aviso `wiki_mayor_que_raw` (solo con ≥ 100 KB en `raw/`) señala una wiki que pesa más que sus fuentes: busca las páginas que copian la fuente y propón resumirlas.
Los avisos de diseño: `vista_con_red` (quita lo que se carga de internet o mételo en el archivo), `vista_color_suelto` (usa las variables de `DESIGN.md`; si el color hace falta, propónlo ahí primero) y `contraste_bajo` (oscurece o aclara el color en `DESIGN.md`, como diff).

## 3. Revisión a juicio (no programática)

Revisa y reporta, con propuesta concreta para cada hallazgo:

- **Contradicciones** entre páginas (misma afirmación con datos distintos): cítalas lado a lado con sus fuentes. Cruza al menos **tres pares** de páginas del mismo tema, uno de ellos elegido al azar, con la tabla de cruce de `/ingest` (regla MAESTRO 12), y anota en el log qué pares fueron.
- **Afirmaciones caducas**: páginas con `fecha` antigua en temas que cambian rápido, o con `caducidad` próxima.
- **Huecos**: `[[pendiente:x]]` que ya podrían promoverse (búscalos con `grep -rn "pendiente:" wiki/`); conceptos o entidades mencionados en varias páginas sin página propia.
- **Reglas sin chequeo automático**: cita `raw/` en las afirmaciones; en las páginas con el aviso `confianza_alta_fuente_unica`, si consta el intento de refutación o la fuente primaria (regla MAESTRO 4).

## 4. Registrar

```bash
python3 scripts/log.py . LINT "<VERDE | ROJO N fallos>; <arreglos aplicados>; <hallazgos a juicio>"
```

Si aplicaste arreglos, vuelve a correr `python3 scripts/lint.py .` y reporta el estado final.
