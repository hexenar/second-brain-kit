---
description: Crea o ajusta el lenguaje de diseño de la wiki (DESIGN.md) con pocas preguntas y una muestra para elegir
argument-hint: "[qué cambiar, opcional]"
---

# ESTILO: $ARGUMENTS

Deja escrito en `DESIGN.md` cómo se ven las páginas de esta wiki, para no decidirlo de nuevo cada vez.
Cuadrante: **Estratégico** · define: humano con IA · actúa: humano con IA (cambios como diff) · aprende: humano

## 1. Leer

- Lee `DESIGN.md`. Lo decidido no se vuelve a preguntar.
- Si el usuario trae referencias (capturas, su logotipo, una página que le gusta), míralas y di en una línea qué tomas de cada una. Se toma la idea, no se copian textos, fotos ni logotipos ajenos.

## 2. Preguntar en una sola tanda

Solo lo que falte, con opciones a/b/c y la recomendada en «a»; un «ok» significa todo «a»:

1. Quién lee y dónde.
2. Carácter: sobrio · cálido · técnico.
3. Color de acento.
4. Letra: del sistema · con serifa del sistema · una propia que el usuario ya tenga.
5. Algo que no quiera ver nunca.

## 3. Enseñar antes de escribir

Haz `vistas/AAAA-MM-DD-muestra-de-estilo.html` con 2 o 3 variantes sobre **contenido real de la wiki**: un título, un párrafo, una tabla, un aviso de cada estado y un botón, en claro y en oscuro. En esta muestra el lint avisará de colores sueltos: es lo esperado, porque todavía no están elegidos.

## 4. Escribir lo elegido

- Muestra el cambio a `DESIGN.md` como **diff** y aplícalo con el OK. Conserva los nombres de las variables: el lint mide el contraste con ellos.
- Añade un renglón al «Historial» con la fecha y lo que cambió.
- Rehaz la muestra solo con la variante elegida.

```bash
python3 scripts/lint.py .
```

Con `contraste_bajo`, oscurece o aclara el color hasta pasar de 4.5:1 y enseña el nuevo. No cierres con avisos en `DESIGN.md`.

## 5. Vistas que ya existían

Lista las que quedaron con colores viejos. Se actualizan cuando se vuelvan a usar, no todas de golpe.
