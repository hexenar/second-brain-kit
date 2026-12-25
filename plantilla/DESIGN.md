# Lenguaje de diseño

Cómo se ve toda página que salga de esta wiki. Claude lo lee antes de dibujar y no pregunta lo que ya está decidido aquí. Es un punto de partida neutro: hazlo tuyo con `/estilo`. Una regla nueva se escribe aquí, con su fecha, y no se queda en el chat.

## 1. Para quién

- **Quién lee:** quien lleva esta wiki. (cámbialo con `/estilo`)
- **Dónde:** primero en el teléfono, después en la computadora.
- **Carácter:** sobrio, claro, sin adornos.

## 2. Colores y letra

Este bloque es la única fuente de colores: cada vista lo copia tal cual en su `<style>` y no usa ningún otro. El lint avisa de un color suelto y de un texto con contraste menor a 4.5:1.

```css
:root {
  --fondo: #F6F6F4;
  --superficie: #FFFFFF;
  --tinta: #1C1F23;
  --tinta-suave: #575D66;
  --linea: #D9DCE0;
  --acento: #1F5FA8;
  --sobre-acento: #FFFFFF;
  --bien: #1E6B3F;
  --atencion: #7A5200;
  --alto: #9B2A20;
  --letra: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --radio: 12px;
}
@media (prefers-color-scheme: dark) {
  :root {
    --fondo: #14171A;
    --superficie: #1E2226;
    --tinta: #ECEEF0;
    --tinta-suave: #A9B0B8;
    --linea: #353B42;
    --acento: #8DB8EC;
    --sobre-acento: #10233A;
    --bien: #8FD3A8;
    --atencion: #E6C36A;
    --alto: #F0A199;
  }
}
```

- Texto de 16 px o más, renglón de 1.5; títulos en 1.25 y 1.75 rem.
- `--acento` solo para lo que se toca y para una cosa destacada por pantalla.
- `--bien`, `--atencion` y `--alto` son estados: siempre con su palabra, nunca el color solo.

## 3. Pantalla

- Se diseña a 390 px de ancho y luego se ensancha. Nada se sale de lado; una tabla ancha se desliza dentro de su marco.
- Lo que se toca mide 44 px o más y se alcanza con el teclado, con el foco visible.
- Primero lo esencial; el detalle se abre al pedirlo (`<details>`). Lo plegado se ve tocable: lleva su signo «+».
- Una sección a la vez: una página con varias secciones abre en lo esencial y enseña cada una sola, con «Atrás» y el paso a la siguiente. Una página corta no se parte.
- Una colección larga (imágenes, plantillas, muestras) va en miniaturas con solo su nombre. Al tocar una se abre completa, y «Volver» regresa al mismo lugar de la lista.
- Claro y oscuro, los dos revisados.
- Movimiento solo donde explica algo, y quieto con `prefers-reduced-motion`.

## 4. Texto

- Poco. Frases cortas, un solo nombre para cada cosa.
- Sin instrucciones de uso, sin «cómo se hizo» y sin repetir lo que la gráfica ya dice.
- Títulos, rótulos y etiquetas se escriben normal: sin todo en mayúsculas y sin letra espaciada.
- Etiqueta solo en la excepción: «Borrador» sí, «Activo» no. Los estados de la sección 2 no cuentan: llevan siempre su palabra.
- El texto ya validado se copia tal cual; no se reescribe para que quepa.

## 5. Datos

- Toda cifra lleva su unidad y su fuente (`raw/...` o la página de la wiki).
- Con grupos chicos, «30 de 36» y no solo el porcentaje.
- Lo que falta se dice («sin dato»); nunca un cero ni un hueco en su lugar.

## 6. Lo que no se hace

- Degradados, emojis e iconos de relleno.
- Letras, imágenes o scripts cargados de internet: la vista abre sin red.
- Colores fuera del bloque de la sección 2.
- Datos personales de terceros, ni como ejemplo.

## 7. Antes de enseñar

- [ ] Vista a 390 px y en computadora, en claro y en oscuro. Si no se pudo mirar, se dice.
- [ ] Cada cifra cotejada con su fuente.
- [ ] Una segunda pasada solo para quitar.
- [ ] `python3 scripts/lint.py .` sin avisos en `DESIGN.md` ni en `vistas/`.

## 8. Historial

- Punto de partida del kit (v1.2.0).
- 25-dic-2026 (v1.2.1): una sección a la vez y colecciones en miniaturas (sección 3); rótulos sin mayúsculas y etiqueta solo en la excepción (sección 4).
