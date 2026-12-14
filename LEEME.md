# Web Esperando al Pródigo · v31 (15 de diciembre de 2026)

Igual que la v30, sin el icono de Instagram en el pie: Instagram ya está arriba en la web. Era una decisión de la v10 (28 de noviembre) que la v17 volvió a poner sin querer. Queda en el registro de cambios para que no vuelva.

# Web Esperando al Pródigo · v30 (15 de diciembre de 2026)

Sobre la v29.1 publicada. Recupera tres cambios elegidos el 7 de diciembre (v16 y v17) que nunca llegaron a la web publicada, y añade un sistema para que no vuelva a pasar.

- **Menú del móvil en barra (opción B).** Barra de secciones que se desliza, sin el icono de las tres rayas.
- **Pie centrado (opción A).** Fondo crema, símbolo, frase, enlaces legales, Instagram y ©.
- **Índice lateral del catecismo con buscador (v16).** Busca por número o palabra y marca la pregunta actual; solo muestra las preguntas ya publicadas. En el móvil sale plegado («Buscar pregunta»). Anterior y siguiente siguen como en la v24, con el texto de cada pregunta.
- **Registro de cambios aprobados.** _comprobaciones/cambios.yml apunta todo lo pedido y aprobado, con su fecha y cómo comprobarlo, y lo que está pendiente.
- **Comprobación antes de publicar.** GitHub ejecuta _comprobaciones/comprobar.py después de construir la web. Si falta algún cambio aprobado, no publica y la web se queda con la última versión buena.
- **Justificado.** Los párrafos evitan líneas muy cortas al final (text-wrap: pretty).

**Regla de trabajo desde la v30.** Cada versión nueva parte de la que está publicada en GitHub, nunca de una copia antigua. Todo cambio pedido se apunta en el registro en el momento de pedirlo. Antes de entregar o subir una versión se ejecuta la comprobación.

## v29.1 (15 de diciembre de 2026), publicada

Estilos y scripts con número de versión (?v=...) para que ningún navegador mezcle una página nueva con estilos antiguos, y signo del bloque «Para pensar» con tamaño fijo en el HTML.

# Web Esperando al Pródigo · v29 (15 de diciembre de 2026)

Igual que la v28. El bloque «Para pensar» (la pregunta de las entradas y los bloques de pregunta dentro del texto) usa el diseño aprobado en Instagram, la opción v5 B: el signo «?» dibujado con el trazo del arco y la llama como punto, grande y en rosa detrás del texto; la etiqueta «Para pensar», la pregunta en la letra de los títulos y la raya terracota. Sustituye al «?» escrito, que se había quedado en la web.

# Web Esperando al Pródigo · v28 (14 de diciembre de 2026)

Igual que la v27. La web se actualiza sola justo después de medianoche (00:03, hora de Madrid), así que las entradas y las preguntas del catecismo salen desde las 00:00 de su día. GitHub puede retrasar estas actualizaciones unos minutos. Se mantiene una segunda actualización de respaldo a las 6:17 (7:17 en verano).

# Web Esperando al Pródigo · v27 (14 de diciembre de 2026)

Revisión completa del diseño sobre la v26.

- **Pie siempre abajo.** En las páginas cortas (Contacto, Cookies, Meditaciones…) el pie va al final de la pantalla, como en el resto.
- **Texto justificado.** Los párrafos y las listas del texto van justificados, con separación de sílabas en español. Títulos, etiquetas, citas, datos, versículos grandes y lo que va centrado se quedan como estaban. En el móvil, los recuadros del catecismo tienen menos margen para que el texto se reparta mejor.
- **Comillas dobles.** Las plantillas M2 y T1 ya no ponen «« »» cuando el texto trae sus propias comillas (pasaba en «Mientras tanto, esperemos en Él»).
- **Un solo estilo de botón.** Todos los botones usan la letra de la web publicada (Lato en negrita).
- **Plantillas nuevas con el estilo de siempre.** E2 a E10: etiqueta en mayúsculas, títulos finos, citas bíblicas como en el resto, sin la ruta «Entradas / …» y con la misma columna de 720 px que el recuadro de contacto.
- **Tarjetas sin hueco vacío.** Las tarjetas y paneles de las entradas sin versículo muestran la frase destacada o el primer versículo de la entrada. Si no hay ninguno, el símbolo se ve más grande.
- **Compartir.** Los botones WhatsApp y Copiar enlace van siempre juntos.
- **Aviso legal.** Titular y contacto en dos líneas.
- **Movimiento.** La entrada suave de la cabecera vuelve a las plantillas nuevas y a R3, que la habían perdido. Comparado página a página con la v15 publicada, no falta ningún movimiento.
- **Ejemplos de entrada.** Se guardan en la carpeta _ejemplos (no se publica) como modelo para cuando haga falta ese tipo de entrada.

# Web Esperando al Pródigo · v26 (14 de diciembre de 2026)

Igual que la v25. Cambian solo los días de las entradas cortas: cada semana, la reflexión sale el lunes y las tres entradas cortas que salen de ella, el jueves, el viernes y el sábado (antes, viernes, sábado y domingo). La primera semana, la reflexión sale el martes 15 de diciembre por el lanzamiento, y las cortas el 17, el 18 y el 19.

# Web Esperando al Pródigo · v25 (14 de diciembre de 2026)

Igual que la v24, con estos cambios:

- **Explicaciones del catecismo aprobadas por Geoconda.** Se ven en las preguntas 1 a 5. Se pueden ocultar desde el panel, en Ajustes.
- **Sin «Repasar» ni «Imprimir lámina».** El final de cada pregunta deja solo el panel para compartir, los enlaces a la pregunta anterior y la siguiente, y la fila con «Todas las preguntas» y «Cómo usarlo con niños pequeños». También se quita el paso que hablaba de esos botones en «Cómo usarlo cada semana».
- **Sin fotos por ahora.** La web no lleva ninguna foto. En el panel desaparecen los campos para subir fotos y las plantillas que solo tienen sentido con foto (E1, E5, I4 y L3, y los bloques Foto con pie y Galería). Las plantillas P2, R2 y E9 siguen disponibles: sin foto muestran el versículo, el texto o el símbolo sobre color.

# Web Esperando al Pródigo · v24 (13 de diciembre de 2026)

Igual que la v23, con el final de cada pregunta del catecismo más ordenado y el pie corregido.

**Final de la pregunta.** El crédito «Catecismo de Spurgeon · © Chapel Library» va pegado al texto de Chapel Library, antes de la explicación para niños. Después hay un solo panel con dos partes, «Para practicar en casa» (Repasar, Imprimir lámina) y «Compártela con otros padres» (WhatsApp, Copiar enlace), con todos los botones iguales. Debajo están los enlaces a la pregunta anterior y a la siguiente, cada uno con el texto de su pregunta. La pregunta 1 solo tiene «Siguiente». Si la siguiente aún no se ha publicado, se avisa de que llega la próxima semana, así nunca hay un enlace a una página que todavía no existe. Al final, «Todas las preguntas» y «Cómo usarlo con niños pequeños» van en una sola fila.

**Pie.** El logotipo pasa de 150 px a unos 230 a 270 px de ancho, según la pantalla, para que sus letras tengan la misma altura que las de los enlaces.

# Web Esperando al Pródigo · v23 (13 de diciembre de 2026)

Igual que la v22, con dos cambios.

**Letra grande, pero sin exagerar, y fluida en cualquier pantalla.** El texto de lectura va de 19 px en el móvil a 20 px en el ordenador, y el general de 18 a 19 px. Ningún texto baja de 16 px. Los tamaños crecen poco a poco entre 360 y 1280 px de ancho, sin saltos. Los títulos de las tarjetas de sección («Pensamientos», «Meditaciones») se ajustan al ancho de la tarjeta para no salirse en el móvil. Probado en 320, 360, 390, 768, 1024, 1280 y 1920 px en todas las portadas, listados, entradas y catecismo.

**Explicación para niños en el catecismo (prueba en las preguntas 1 a 5).** Bajo la pregunta, la respuesta y los versículos de Chapel Library aparece un bloque aparte, «Para explicárselo a los niños», con un «¿Por qué?» y dos preguntas «Para hablar en familia». Lleva una nota que dice que el texto es de Esperando al Pródigo y no forma parte del catecismo. En el panel, cada pregunta tiene dos campos nuevos (Explicación y Para hablar en familia), y en Ajustes hay un interruptor para mostrar u ocultar todas las explicaciones a la vez. Las preguntas sin explicación se ven igual que antes.

# Web Esperando al Pródigo · v22 (13 de diciembre de 2026)

Igual que la v21, con el **crédito de Chapel Library más discreto**: una sola línea corta, «Catecismo de Spurgeon · © Chapel Library», al pie de cada página del catecismo, en gris y separada por una raya fina. Se quita la mención repetida de la entradilla. El crédito completo sigue en el Aviso legal y en la lámina para imprimir.

---

# Web Esperando al Pródigo · v21 (13 de diciembre de 2026)

Igual que la v20, con el **movimiento de la vela**: en la portada el arco se dibuja, la vela sube desde el suelo, la llama se enciende sobre ella, un halo cálido respira alrededor y la llama tiembla despacio. El símbolo pequeño hace lo mismo. El icono pequeño de llama (separador de los textos y plantilla P4) pasa a ser también una vela entera. Si el móvil u ordenador tiene activado «reducir movimiento», todo se ve quieto, con el halo encendido.

---

# Web Esperando al Pródigo · v20 (13 de diciembre de 2026)

Igual que la v19 (plantillas en rotación), con tres cambios:

- **Catecismo para padres con niños pequeños.** La página del catecismo abre con una presentación dirigida a los padres: qué es el catecismo y cómo usarlo cada semana con los niños (leer en voz alta, repetir durante la semana, leer los versículos, Repasar e Imprimir lámina). Cada pregunta enlaza a esa presentación. El texto se edita en el panel, en «Catecismo · presentación para padres».
- **Símbolo con la vela entera.** El arco lleva dentro la vela completa (cuerpo y llama), como en la propuesta «La luz encendida». Cambia en la cabecera, el pie, el favicon, la portada, las tarjetas sin foto y la imagen para compartir (`assets/compartir.png`, que además pasa a decir «padres»).
- **Letra más grande en toda la web**, pensando también en personas mayores: el texto de lectura pasa de 19 a 21 px, el resto de 18 a 20 px, los botones son más grandes y ningún texto baja de 16 px.

Las fechas de publicación no cambian: reflexión el lunes y las piezas que salen de ella el jueves, el viernes y el sábado. La web las publica sola cada mañana a las 6:17.

---

# Web Esperando al Pródigo · v19 (13 de diciembre de 2026)

Igual que la v18, con un cambio: **las plantillas de las entradas van rotando**.

- Todas las entradas tienen la plantilla en «Automática», también las 16 programadas.
- Cada entrada de un tipo toma la siguiente plantilla de la lista de su tipo, así dos entradas seguidas del mismo tipo nunca se ven iguales. Las listas están mezcladas y se pueden cambiar en `_data/rotacion.yml`:
  - Pensamiento: P3, E9, P1, P4, E3, P2
  - Reflexión: R2, E6, R1, R3, E1, E2
  - Meditación: M2, M1, E2
  - Palabra: E2, W1, W2, E8
  - Testimonio: E4, T1, T3, T2
- Las plantillas que necesitan algo solo entran si la entrada lo tiene: E1 necesita foto, E2 versículo, E8 preguntas y T2 saludo.
- La plantilla de cada entrada no cambia de un día a otro: depende de su orden dentro de su tipo, y las entradas nuevas se añaden al final.
- Las series siguen usando E10 y las entradas con dos fotos o más, E5.
- Para fijar una plantilla concreta en una entrada, se elige en su campo «Plantilla». Para volver a la elección según el contenido de la v18, en Ajustes de la web, «Plantillas automáticas de las entradas» › «Según el contenido».

---

# Web Esperando al Pródigo · v18 (13 de diciembre de 2026)

Hecha sobre la versión publicada (v15, la del repositorio el 7 de diciembre). No incluye los cambios de menú y pie de la v16 y la v17, que no se llegaron a subir.

## Qué añade la v18

Nada de lo publicado cambia de aspecto: las 16 entradas programadas, la portada y las secciones se ven igual. Lo nuevo hay que elegirlo en el panel o se activa solo en entradas nuevas con la plantilla en «Automática».

- **Diez plantillas de entrada más (E1 a E10):** E1 Con foto de portada, E2 Pasaje en cabecera, E3 Pensamiento en tarjeta, E4 Testimonio, E5 Fotos (una, en rejilla o en carrusel), E6 Lectura larga, E7 Oración, E8 Estudio bíblico con preguntas, E9 Texto sobre foto y E10 Serie en varias partes.
- **Plantilla automática según el contenido.** Si una entrada tiene la plantilla en «Automática», la web elige sola: serie → E10; dos fotos o más → E5; pensamiento con foto → P2, sin foto → P1; testimonio con «antes» y «después» → T3, con saludo → T2, si no T1; palabra con puntos → W2, con preguntas → E8, si no W1; meditación con oración y pregunta → M2, si no M1; reflexión con foto → R2, sin foto y de más de 1.200 palabras → E6, si no R1. Las entradas que ya tienen plantilla elegida no cambian.
- **Ocho portadas (I1 a I8)** en «Ajustes de la web › Diseño de la portada»: Lema y destacado, Revista, Diario sencillo, Bienvenida con foto, Por secciones, Ventana, Periódico y Carrusel de destacadas. Viene puesta «Actual». La opción «Automática» cambia sola según crece el blog: menos de 6 entradas, la actual; de 6 a 20, I5; más de 20, I2 si la mayoría tiene foto o I7 si no; con 3 o más entradas marcadas como destacadas, I8.
- **Siete listados (L1 a L7)** para la página Entradas y para cada sección, en Ajustes: Tarjetas con imagen, Lista compacta, Rejilla de fotos, Por meses, Destacado y lista, Tarjetas de color y Con buscador. Viene puesto «Actual». Con «Automático»: Pensamientos L2, Palabra L5, Testimonios L6, Reflexiones y Meditaciones L1 o L6 según tengan foto, y Entradas L1 hasta 30 entradas y L7 (buscador) a partir de ahí.
- **Página nueva «Por meses»** en /archivo/, enlazada desde Entradas.
- **Catecismo:** en cada pregunta, botones «Repasar» (tarjeta que se gira para ver la respuesta) e «Imprimir lámina» (hoja con la pregunta, líneas para escribir y el primer versículo citado). El diseño de cada pregunta se puede elegir: C1 Ficha, C2 Para niños o C3 Conversación. La página general puede ser la actual, C4 Recorrido o C7 Por temas, y hay una página nueva /catecismo/temas/. Los temas son una agrupación orientativa y se cambian en el panel, en «Temas del catecismo».
- En C1 la etiqueta dice «Pregunta N», sin «de 82».
- **Campos nuevos en las entradas:** «Destacar en la portada», «Más fotos», «E4: testimonio de otra persona», «E8: preguntas para pensar», «E8: para esta semana» y los tres campos de «Serie».

## Subir la v18

Sube **todo el contenido** de esta carpeta al repositorio esperandoalprodigo.github.io (Add file › Upload files), incluidos los archivos ocultos `.pages.yml` y la carpeta `.github`, y pulsa Commit changes. La web se vuelve a publicar sola en uno o dos minutos.

---

# Web Esperando al Pródigo · v3 (17 de noviembre de 2026)

Cambios respecto a la v2: bloques dentro del texto, botones para compartir por WhatsApp y copiar el enlace, la foto de la entrada aparece al compartir, publicación programada y fotos reducidas al publicar. El panel usa la sintaxis comprobada en la documentación de Pages CMS.

Cambios respecto a la v1: pie de página reducido a una línea (logotipo, Instagram, Contacto y páginas legales; los créditos de la Biblia y del catecismo quedan en el Aviso legal) y correo de contacto esperandoalprodigo@gmail.com.

Web hecha con Jekyll para publicar gratis en GitHub Pages. Geoco escribe desde el panel Pages CMS, sin tocar código.

## Qué incluye

- **Portada** con el lema, las últimas entradas, el catecismo de la semana, «Sobre mí» e Instagram.
- **Cinco tipos de entrada** con sus plantillas: Pensamiento (P1 a P4), Reflexión (R1 a R3), Meditación (M1 y M2), Palabra (W1 y W2) y Testimonio (T1 a T3). Todas funcionan con foto y sin foto. Si el texto es largo y tiene subtítulos, aparece un índice solo.
- **Bloques** que se añaden a cualquier entrada: cita destacada, versículo, foto con pie, galería, separador, oración y pregunta para pensar.
- **Catecismo de Spurgeon** con las 82 preguntas y respuestas copiadas literalmente del PDF de Chapel Library (archivo _data/spurgeon.yml). Cada semana Geoco solo escribe el número de la pregunta, el porqué y la pregunta para la familia. Plantillas C1 (ficha) y C2 (versión para niños).
- **Páginas:** Entradas, una por sección, Catecismo, Sobre mí, Contacto, Aviso legal, Privacidad, Cookies y página de error.
- **Ajustes** desde el panel: colores (Actual, Más nítido o Bloques oscuros; viene puesto Más nítido), lema, qué se ve en la portada, menú, Instagram, correo y nombre de la titular.
- Tipografías Josefin Sans y Lato servidas desde la propia web, sin cookies ni analítica.

## Pendiente antes de publicar

1. En «Ajustes de la web»: nombre y apellidos de Geoconda (salen en el aviso legal y la privacidad). El correo ya está puesto.
2. En «Sobre mí»: título, resumen y texto de Geoco.
3. Revisar los textos de Aviso legal, Privacidad y Cookies, y poner la fecha de publicación.
4. Borrar las entradas de ejemplo (llevan un aviso amarillo) cuando haya entradas reales.

## Publicar en GitHub Pages (una sola vez)

1. Entrar en GitHub con la cuenta esperandoalprodigo.
2. Crear un repositorio nuevo llamado exactamente **esperandoalprodigo.github.io**, público.
3. En el repositorio, «Add file» › «Upload files», y arrastrar **el contenido** de esta carpeta (no la carpeta). En Mac, los archivos que empiezan por punto (.pages.yml) están ocultos: pulsar Cmd + Mayúsculas + punto en el Finder para verlos y arrastrarlos también.
4. «Commit changes».
5. Settings › Pages › Build and deployment › Source: **GitHub Actions**. No hace falta elegir nada más: la carpeta .github ya trae el proceso «Publicar la web».
   (La carpeta .github también está oculta en el Finder: hay que subirla igual que .pages.yml.)
6. A los pocos minutos la web está en https://esperandoalprodigo.github.io

## Conectar el panel de escritura

1. Ir a https://app.pagescms.org y entrar con la cuenta de GitHub.
2. Elegir el repositorio esperandoalprodigo.github.io.
3. Aparecen Entradas, Catecismo, Sobre mí y Ajustes de la web. Al guardar, la web se actualiza sola en uno o dos minutos.

## Conectar el dominio esperandoalprodigo.es (cuando esté comprado)

1. En GitHub: Settings › Pages › Custom domain: esperandoalprodigo.es. Guardar.
2. En Hostalia, zona DNS del dominio:
   - Cuatro registros A para @ con estas IP: 185.199.108.153, 185.199.109.153, 185.199.110.153 y 185.199.111.153.
   - Un registro CNAME para www que apunte a esperandoalprodigo.github.io
   - Quitar los registros A que Hostalia trae por defecto para @.
3. Cuando GitHub marque el dominio como correcto, activar «Enforce HTTPS».
4. En _config.yml cambiar la línea url por: url: "https://esperandoalprodigo.es"
5. En «Ajustes de la web», cambiar el correo a contacto@esperandoalprodigo.es cuando ese buzón exista.

Los cambios de DNS pueden tardar unas horas.

## Escribir una entrada

1. Panel › Entradas › Nueva.
2. Título, tipo y plantilla (si no se elige, se usa la primera de su tipo).
3. Foto, versículo y cita son opcionales; la plantilla se adapta a lo que haya.
4. Los versículos se copian literalmente de la Reina-Valera 1960.
5. En los testimonios, nunca nombres ni fotos de los hijos, y solo con permiso de quien lo cuenta.

## Bloques dentro del texto

En la entrada, añade los bloques en «Bloques». Para colocar uno entre párrafos, escribe en el texto una línea que solo diga [[1]] (para el primer bloque), [[2]] (para el segundo)... Los bloques que no coloques aparecen al final.

## Programar publicaciones

Pon una fecha futura en la entrada o en la pregunta del catecismo. Se guarda pero no se ve hasta ese día: cada mañana, hacia las 6:00 (hora de España), la web se vuelve a publicar sola y saca lo que toque. Si el repositorio pasa 60 días sin ningún cambio, GitHub pausa esta tarea automática; se reactiva en la pestaña Actions.

## Fotos

Al publicar, las fotos de más de 300 KB se reducen solas a un máximo de 1600 px y se corrigen si salen giradas. Aun así, conviene subir fotos horizontales para la portada de las entradas y no subir capturas de pantalla con datos personales.

## Créditos

- Texto bíblico: Reina-Valera 1960 © Sociedades Bíblicas en América Latina, 1960. Renovado © Sociedades Bíblicas Unidas, 1988.
- Catecismo de Spurgeon © Chapel Library, uso gratuito con mención.
- Tipografías Josefin Sans y Lato: licencia SIL Open Font License.
