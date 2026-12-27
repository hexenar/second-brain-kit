# Lecciones de uso

Lo que se aprendió usando el kit a diario. No son reglas del vault (esas viven en `CLAUDE.md`); son hábitos de quien lo opera.

1. **El script calcula, el modelo redacta.** Todo lo que tenga que salir igual cada vez (conteos, fechas, integridad, cálculos) va en un script con pruebas. El modelo lee el resultado y lo explica.
2. **Las reglas se escriben una vez.** Si te descubres repitiendo una instrucción en el chat, va a `CLAUDE.md`. Si repites un flujo, se vuelve un slash command.
3. **Archivos, no texto pegado.** Mete la fuente en `raw/` y pásale la ruta. Lo que se pega en el chat no queda registrado ni se puede auditar.
4. **Plan antes de editar.** Pide el plan, contéstalo y solo entonces deja que escriba. El `/ingest` ya lo hace así.
5. **Nada está hecho sin evidencia.** Pide que corra el lint o las pruebas y que te muestre la salida.
6. **Lo validado se mueve, no se reescribe.** Un texto que ya revisaste se copia tal cual. Si el modelo lo «mejora», hay que revisarlo de nuevo.
7. **Un error que se repite se vuelve regla, y la regla nace con su chequeo** (regla MAESTRO 9).
8. **Cierra cada sesión.** Antes de terminar: que actualice lo que cambió, registre en el log y te deje un prompt para retomar en una ventana nueva. La siguiente sesión arranca sin depender de la memoria.
9. **Ubica cada operación en la matriz de decisiones** antes de automatizarla (ver `derechos-de-decision.md`).
10. **El script propone, tú decides, el script aplica.** Un script que escribe corre primero en ensayo y enseña qué cambiaría; solo escribe con una opción explícita (p. ej. `--ejecutar`) y deja copia de lo que toca.
11. **Coteja primero la identidad de la fuente, después la cifra.** Antes de comprobar un número, comprueba que el documento es el que dice ser (título y autor, o DOI). Una cifra exacta tomada del documento equivocado pasa cualquier revisión.
12. **Los conteos se recuentan en disco.** Cuántas páginas, fuentes o pendientes hay se mide con un comando en el momento; no se toma de la memoria, del chat ni de un documento que lo decía ayer.
13. **Una corrección deja rastro.** Cuando una cifra de la wiki no coincide con su fuente, se anota qué decía y qué dice la fuente (sección «Divergencias»); no se sobrescribe en silencio.
14. **Las decisiones largas se contestan con opción múltiple.** Para validar una tabla larga: la tabla completa y pocas preguntas con opciones a/b/c, donde «a» deja todo como está. Un «ok» significa todo «a».
15. **Lo que no debe romperse va en un candado, no en un texto.** Una regla escrita depende de que el modelo la recuerde; un permiso negado, no. Se puede esperar a un modelo mejor para lo que hoy hace a medias, pero no para una garantía.
16. **El límite es quien revisa.** El trabajo se produce más rápido de lo que alguien lo decide. Poda la cola de pendientes cada cierto tiempo y no automatices algo que solo la alargue.
17. **Pocas instrucciones, con su razón y sin gritos.** Repasa `CLAUDE.md` cada tanto: quita lo que ya no hace falta, las mayúsculas y las órdenes de delegar todo. Un cambio a la vez, con copia, para saber qué ayudó.
18. **Mirar cuesta menos que leer.** Un boceto con 2 o 3 variantes antes de construir y una página de avance en un trabajo largo ahorran vueltas (`/mostrar`).
19. **El diseño también se escribe una vez.** Colores, letra y lo que no se hace viven en `DESIGN.md`. Si corriges lo mismo en dos páginas, es una regla que falta ahí.
20. **Aclara antes de construir.** Pide que te pregunte lo que cambiaría el resultado, una cosa a la vez y con su recomendación, hasta que lo demás ya no importe. Corregir una respuesta cuesta menos que rehacer una página.
21. **Pide la lista de lo que decidió sin preguntarte.** Al entregar, una tabla corta: decisión, otras opciones y por qué. Así corriges un gusto antes de que se repita en todo lo demás. (Idea de Thariq Shihipar, https://x.com/trq212/status/2136923689232855137)
22. **Pregunta qué no se comprobó.** Antes de revisar una entrega: qué sería más difícil de deshacer, qué se corrió para comprobarlo y qué quedó sin comprobar. Ahí conviene mirar primero. (Idea de Addy Osmani, https://x.com/addyosmani/article/2136723307953262903)
23. **Una página que explica se prueba con alguien que no sabe.** Las pruebas miden si cabe y si funciona, no si se entiende. Pide que otro agente, sin contexto, la lea y diga qué entendió y dónde se perdió.
