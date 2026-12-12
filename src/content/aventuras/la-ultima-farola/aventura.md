---
titulo: La Última Farola
subtitulo: Una luz que nadie encendió, una emisaria hecha de velos y un barco hundido que guarda un cofre.
gancho: "La feria se ha ido, pero en lo alto de la colina sigue encendida una farola dorada… y a sus pies alguien ha dejado un círculo de velas apagadas. ¿Las encenderéis para hablar con la misteriosa Dama de los Mil Velos? Su mensajera os pondrá a prueba, y quizá os ofrezca un trabajo: encontrar un cofre en un naufragio vigilado por arpías."
resumen: Continuación de La Feria del Misterio en dos sesiones. Los héroes deciden si llaman a la Dama de los Mil Velos; su emisaria los pone a prueba con acertijos, retos y un combate, y les encarga recuperar un cofre del naufragio de la Rosa de los Vientos.
publico: ninos
edad: 6-12 años
nivel: 2-3
jugadores: 4 (3-5)
duracion: 2 sesiones de 2-2,5 horas
ambientacion: La colina donde estuvo el Festival de los Mil Velos, en el Valle Verde, y la Playa del Ancla Rota, en la costa, con el naufragio de la Rosa de los Vientos.
portada: /aventuras/la-ultima-farola/portada.jpg
etiquetas: [continuación, acertijos, arpías, naufragio, mazmorra, dos sesiones]
estado: borrador
fecha: 2026-12-12
pnj:
  - nombre: Velina, la Emisaria
    rol: Mensajera de la Dama de los Mil Velos
    descripcion: Figura alta envuelta en velos que flotan sin viento. Donde debería tener la cara arde una llama tranquila. Habla con amabilidad, pero nunca dice si es buena o mala. Pone a prueba a los héroes porque no se fía de ellos.
  - nombre: La Dama de los Mil Velos
    rol: Misterio (no aparece)
    descripcion: Solo se la conoce por sus cartas y por su sello de velo dorado. Era la jefa de Silas, pero ahora ofrece trabajo a los héroes. Promete pagar, y lo que de verdad quiere está envuelto en un velo.
  - nombre: Candelillas
    rol: Enemigos · sesión 1
    descripcion: Duendecillos de cera, del tamaño de un gato, con una mecha encendida en la cabeza. Al llegar a 0 vidas se derriten y se esfuman en humo dorado.
  - nombre: Cirio Mayor
    rol: Enemigo · sesión 1 (solo si fallan una prueba)
    descripcion: Una vela gigante con brazos de cera blanda que gotea. Pegajoso y lento, pero duro.
  - nombre: Tía Marela
    rol: Pescadora del pueblo de la costa
    descripcion: Pescadora de pelo blanco y voz de trueno. Conoce todas las playas y sabe cuándo baja la marea.
  - nombre: Graznilda y sus hermanas
    rol: Arpías de la Playa del Ancla Rota
    descripcion: Graznilda es la jefa y cree que canta como los ángeles (canta fatal). Sus hermanas, Chirra y Pluma, le dan siempre la razón. Les encanta todo lo que brilla. Se puede hablar con ellas o luchar.
  - nombre: Marineros de niebla
    rol: Enemigos del naufragio
    descripcion: Niebla con forma de marinero que sigue haciendo la guardia en el barco hundido. Al caer se deshacen en espuma. Obedecen órdenes dadas desde el timón.
  - nombre: Pinzarrota
    rol: Guardián del cofre (bodega)
    descripcion: Un cangrejo enorme, viejo y gruñón, que duerme encima del cofre del capitán. Le chifla el pescado seco.
seguimiento:
  objetos:
    - Vela-guía (regalo de Velina)
    - Carta de la Dama (misión)
    - Mapa del naufragio (botella)
    - Diario del capitán
    - Pescado seco (cocina)
    - Brújula de la Rosa
    - Espejo envuelto en velo
  enemigos:
    - { nombre: Candelilla 1, vidas: 5 }
    - { nombre: Candelilla 2, vidas: 5 }
    - { nombre: Candelilla 3, vidas: 5 }
    - { nombre: Candelilla 4, vidas: 5 }
    - { nombre: Cirio Mayor, vidas: 16 }
    - { nombre: Graznilda, vidas: 16 }
    - { nombre: Chirra, vidas: 9 }
    - { nombre: Pluma, vidas: 9 }
    - { nombre: Cangrejo gigante 1, vidas: 8 }
    - { nombre: Cangrejo gigante 2, vidas: 8 }
    - { nombre: Marinero de niebla 1, vidas: 9 }
    - { nombre: Marinero de niebla 2, vidas: 9 }
    - { nombre: Pinzarrota, vidas: 26 }
pantalla:
  - titulo: Enemigos · sesión 1
    pagina: 6
    emoji: 🕯️
    cabecera: [Quién, Def., Vidas, Ataque]
    filas:
      - ["Candelilla (una por héroe)", "11", "5", "Chispa +3, 1d4+1. Al caer se esfuma en humo dorado"]
      - ["Cirio Mayor (solo si fallaron una prueba)", "12", "16", "Goterón +4, 1d6+2 · Cera pegajosa (Des DC 11)"]
    notas:
      - "Soplar una candelilla: acción, Constitución DC 12; si lo logra, pierde 3 vidas."
      - "Escalado: 3 jugadores, Cirio Mayor 12 vidas. 5 jugadores, Cirio Mayor 20 vidas."
  - titulo: Enemigos · sesión 2
    pagina: 6
    emoji: 🦀
    cabecera: [Quién, Def., Vidas, Ataque]
    filas:
      - ["Graznilda (arpía jefa)", "11", "16", "Garras +3, 1d6+1 · Canto embelesador (Sab DC 11)"]
      - ["Chirra y Pluma (cada una)", "11", "9", "Garras +3, 1d4+1. Huyen si cae Graznilda"]
      - ["Cangrejo gigante ×2", "15", "8", "Pinza +3, 1d6+1"]
      - ["Marinero de niebla ×2", "10", "9", "Golpe helado +3, 1d6. Obedece órdenes del timón"]
      - ["Pinzarrota", "15", "26", "Pinza +4, 1d8+2 · Agarre (Fue DC 12)"]
    notas:
      - "Pinzarrota se calma con el pescado seco de la cocina (C5) o con Sabiduría (trato con animales) DC 13."
      - "Cofre: Este → Sur → Oeste → Norte (el camino del sol). Si fallan, chorro de agua salada y vuelta a empezar."
descargas: []
---

## 1. Configuración de la aventura

- **Es la continuación de La Feria del Misterio.** Empieza justo donde terminó: la carta del lodo de Silas y la última farola que se encendió sola.
- **Nivel de los personajes:** 2. Suben a nivel 3 al abrir el cofre del naufragio (final de la sesión 2).
- **Número de jugadores:** 4 (escalado para 3 y 5 en cada combate).
- **Duración:** dos sesiones de 2-2,5 horas.
  - **Sesión 1, «La Última Farola»:** las velas, la Emisaria, sus pruebas y la carta con la misión.
  - **Sesión 2, «El naufragio de la Rosa de los Vientos»:** el acertijo de la carta, la playa con las arpías, el mapa enterrado y el barco hundido.
- **Mapas:** para la sesión 1 sirve el mapa **La feria maldita** de La Feria del Misterio (la feria vacía). Para la sesión 2, el **mapa del naufragio del kit de inicio** (*Los dragones de la isla de la Tormenta*), con las zonas **C1 a C9** tal como vienen marcadas. La playa basta con dibujarla en un folio (ver «Las señales de la playa»).

> [!DM]
> **La aventura en un minuto.** En la colina donde estuvo la feria queda una farola encendida y un círculo de velas apagadas para llamar a la Dama de los Mil Velos. Los héroes deciden si las encienden. A medianoche llega Velina, su emisaria. No se fía de ellos («no sois Silas») y los pone a prueba: tres acertijos, un reto de destreza para cada héroe y, al final, una pelea contra duendes de cera. Si fallan una prueba, Velina desaparece y los deja con la pelea. En los restos de cera aparece una carta de la Dama: si recuperan su cofre del naufragio de la Rosa de los Vientos, el oro será para ellos. En la sesión 2 descifran la carta (el escondite está en la Playa del Ancla Rota), hablan o pelean con unas arpías presumidas, buscan las señales de la playa para desenterrar el mapa del naufragio, lo descifran y exploran el barco hasta abrir el cofre del capitán. Dentro está su paga… y un espejo envuelto en un velo que la Dama quiere para ella.

> [!DM]
> **Que nunca quede claro si la Dama es buena o mala.** Velina es amable pero inquietante; paga lo que promete, pero no explica nada. Si los niños preguntan «¿es buena?», responde siempre con otra pregunta o con un enigma. La decisión final (entregar o no el espejo) es el gancho de la próxima aventura.

## 2. Personajes importantes (PNJ)

| Nombre | Rol | Qué quiere | Cómo hablarlo |
|---|---|---|---|
| Velina, la Emisaria | Mensajera de la Dama | Saber si los héroes son de fiar y darles la misión | Voz suave y lenta. Nunca contesta del todo. Le gusta la gente que pregunta antes de actuar |
| La Dama de los Mil Velos | Misterio | El espejo envuelto en un velo que está en el cofre | Solo por carta. Frases cortas, elegantes, un poco frías |
| Tía Marela | Pescadora | Que nadie se meta en el barco con la marea alta | A gritos, con refranes de mar |
| Graznilda | Arpía jefa | Que alguien admire su canto y cosas que brillen | Muy presumida y teatral. Se ofende enseguida y se le pasa enseguida |
| Pinzarrota | Cangrejo gigante | Dormir y comer pescado seco | Solo hace ruidos: «clac, clac» |

---

## Sesión 1 · La Última Farola

## 3. Capítulo 1: el círculo de velas

### Apertura

> Ha pasado una semana desde que el Príncipe Aerion volvió a casa. En el pueblo todavía se habla de vosotros, y Fliflas canta vuestra canción en la taberna cada noche… aunque sigue desafinando. Pero hay algo que nadie se explica: en lo alto de la colina donde estuvo la feria ya no queda ni una carpa ni un kobold, y sin embargo **la última farola sigue encendida**. Nadie le echa aceite. Nadie le cambia la vela. Brilla dorada, noche tras noche. Esta tarde, un niño del pueblo ha bajado corriendo de la colina diciendo que a los pies de la farola ha aparecido algo nuevo.

> [!DM]
> Antes de empezar, pregunta a cada jugador qué ha hecho su héroe esta semana con su parte del tesoro. Es un buen calentamiento y te dice quién quiere protagonismo.

### La colina

Pon el mapa de **la feria maldita** (o la feria vacía) y deja que suban por la colina.

> La colina está en silencio. Solo quedan marcas en la hierba donde estuvieron las carpas, algún confeti aplastado y la farola: alta, de hierro negro, con una llama dorada que no tiembla aunque sople el viento. A sus pies, en la hierba, alguien ha colocado **siete velas blancas en círculo**, todas apagadas. En el centro del círculo hay una piedra plana con unas letras escritas con cera dorada:
>
> *«Quien quiera hablar con la Dama, que encienda las velas y espere a la medianoche.»*

**Investigar el círculo.** Cada héroe puede probar una tirada; ninguna es obligatoria.

| Tirada | Si lo logra |
|---|---|
| Inteligencia (arcanos) **DC 12** | Es un círculo de llamada: sirve para que alguien venga a hablar. Además, mientras las velas ardan, **lo que venga no podrá salir del círculo**. ¿Es una protección para vosotros… o una jaula para el visitante? |
| Sabiduría (percepción) **DC 10** | Hay gotas de cera dorada en la hierba que van hacia la farola, como si alguien hubiera caminado desde ella hasta el círculo… y de vuelta. |
| Inteligencia (historia) **DC 13** | Recuerdas un cuento de viejas: la Dama de los Mil Velos manda mensajeros que «no son de carne», y nunca pide nada sin dar algo a cambio. |
| Sabiduría (perspicacia) **DC 12** | No notas trampa ni malicia en las velas. Pero tampoco bondad. Es como mirar el agua de un pozo: no se ve el fondo. |

### La decisión: ¿encender las velas?

> [!DM]
> Deja que lo hablen. Es **su** decisión y la aventura cambia un poco según lo que elijan. No les metas prisa: que voten si hace falta. Si alguno propone esconderse y mirar, perfecto, eso cuenta como no encenderlas.

#### Si encienden las velas

> En cuanto prende la última vela, las siete llamas se vuelven doradas a la vez. No pasa nada más. Esperáis. La luna sube. Un búho ulula. Justo a medianoche, el humo de las velas no sube hacia el cielo: se queda flotando dentro del círculo, se enrosca, se estira… y se convierte en velos. Decenas de velos finísimos que flotan sin viento alrededor de una figura alta. Donde debería tener la cara, arde una llama tranquila.

Velina aparece **dentro del círculo** y no puede salir mientras ardan las velas. Es cortés y tranquila. Ver «Velina habla».

**Recompensa de esta rama:** si superan todas las pruebas, Velina les da la **Vela-guía**.

#### Si NO encienden las velas: la polilla en el cristal

> Decidís no tocar las velas. La noche avanza, la luna sube… y a medianoche la llama de la farola **se encoge**. Del cristal sale un golpeteo suave: toc, toc, toc. Al acercaros veis que dentro de la farola, del tamaño de vuestro dedo, hay una figurita hecha de velos con una llamita por cara. Golpea el cristal con sus manos diminutas. Su voz suena muy lejos: «¿Prudentes, eh? Me gusta. Pero así no podemos hablar. ¿Me abrís la puertecita?»

Los héroes vuelven a decidir:

- **Abren la farola:** Velina sale, crece hasta su tamaño normal y queda **libre, sin círculo que la sujete**. Es más juguetona y más inquietante: camina alrededor de los héroes mientras habla y a veces aparece a su espalda. Las pruebas son las mismas. **Recompensa:** si superan todas las pruebas, les da el **Ojo de Polilla** en vez de la Vela-guía.
- **No la abren:** Velina hace las pruebas desde dentro del cristal (los velos dibujan en el vidrio los acertijos y los retos). No puede dar regalos a través del cristal: si superan las pruebas, solo reciben la carta. Al amanecer la farola se apaga **para siempre** y el cristal queda vacío.

> [!DM]
> Todas las ramas llevan a las mismas pruebas y a la misma carta. Lo que cambia es **cómo se siente** la escena y el regalo. Si dudan mucho, que Velina diga: «Podéis iros. Pero mañana la farola seguirá aquí, y yo también».

| Ojo de Polilla | Vela-guía |
|---|---|
| Una canica de cristal gris con una polilla dorada dentro. **Una vez por sesión**, quien la mire ve en la oscuridad total durante una escena y tiene **ventaja** en una tirada para encontrar algo escondido. | Una vela corta que arde sin consumirse y no se apaga con el agua ni con el viento. Ilumina como una antorcha. **Una vez por sesión**, su llama se inclina hacia lo que el grupo busca: ventaja en una tirada de orientación o de búsqueda. |

### Velina habla

> «No sois Silas. Silas era torpe y vosotros… vosotros lo vencisteis. Eso os hace interesantes. Mi señora, la Dama de los Mil Velos, necesita manos que no tiemblen y cabezas que no se pierdan. Pero yo no me fío de quien no conozco. Así que os pondré a prueba. Primero, vuestras cabezas. Luego, vuestras manos. Y al final… veremos cómo os cuidáis los unos a los otros.»

**Respuestas para las preguntas típicas** (que nada quede claro del todo):

| Si preguntan… | Velina responde |
|---|---|
| ¿Eres buena o mala? | «¿La luz es buena? Pregúntale a la polilla.» |
| ¿Quién es la Dama? | «Alguien que lleva mil velos. Si le quitas uno, quedan novecientos noventa y nueve.» |
| ¿Era la jefa de Silas? | «Silas trabajaba para ella. Ahora ya no trabaja para nadie. Las dos cosas son verdad.» |
| ¿Qué queréis de nosotros? | «Un recado. Bien pagado. Os lo dirá su carta, si la merecéis.» |
| ¿Y si no queremos? | «Entonces os despedís, y yo me apago. Nadie os obligará.» |
| ¿Qué pasó con la feria? | «Las ferias se van. Las farolas se quedan.» |

> [!DM]
> Si un niño se asusta, que Velina se agache, ponga la llamita a su altura y le diga: «Tranquilo. Esta noche no voy a hacer daño a nadie. Solo quiero conoceros».

## 4. Capítulo 2: las pruebas de Velina

> [!REGLA]
> **Cómo se pierde una prueba.** Hay dos pruebas antes del combate. Cada una se **supera o se falla como grupo** (abajo se explica cómo). Si fallan una, Velina desaparece al momento y empieza la pelea (ver «La última prueba»). Las pruebas están pensadas para que con esfuerzo se superen: no hace falta que todos acierten.

### Primera prueba: las cabezas (acertijos)

> Velina levanta un brazo y los velos se apartan. En el aire, escritas con humo dorado, aparecen unas palabras. «Tres preguntas. Podéis pensar juntos. Si acertáis dos, seguimos.»

Lee cada acertijo en voz alta. El grupo puede hablarlo y tiene **dos intentos por acertijo**. La prueba se supera si aciertan **al menos dos de los tres**.

| Acertijo | Respuesta |
|---|---|
| «Cuando soy joven soy alta y, cuando soy vieja, bajita. Cuanto más brillo, más pronto me acabo. ¿Qué soy?» | **Una vela** |
| «Si me das de comer, crezco; si me das de beber, me muero. ¿Qué soy?» | **El fuego** |
| «Cuanto más grande me hago, menos se ve. ¿Qué soy?» | **La oscuridad** |

**Acertijo extra (para jugadores mayores, o si se atascan y quieres otra oportunidad):**

> «Tengo cinco velas encendidas. El viento apaga dos. ¿Cuántas velas me quedan mañana por la mañana?»

**Respuesta:** **dos**, las que se apagaron. Las otras tres se han consumido por completo durante la noche. Si lo aciertan, cuenta como un acierto más.

> [!PISTA]
> Un héroe puede tirar Inteligencia **DC 10** para que el humo dorado dibuje una pista: una vela que se derrite, una hoguera con una gota de agua encima, una noche sin estrellas.

> Si aciertan: «Buenas cabezas», dice Velina, y el humo se convierte en una lluvia de chispitas que no queman.

### Segunda prueba: las manos (un reto por héroe)

> «Ahora quiero ver de qué es capaz cada uno de vosotros.» Velina sopla suavemente y las llamas de la farola y de las velas se inclinan como si hicieran una reverencia. «Uno por uno. Lo que mejor sabéis hacer.»

Cada héroe hace **el reto de su clase**. Dificultad **12**. La prueba se supera si acierta **al menos la mitad del grupo** (2 de 4, 2 de 3, 3 de 5). Un héroe que no esté tirando puede **ayudar** a otro si explica cómo lo hace: el que tira lo hace con **ventaja** (cada héroe solo puede ayudar una vez).

| Clase | Reto de Velina | Tirada |
|---|---|---|
| Guerrero | Sostener la farola, que de pronto pesa como un yunque, sin que la llama se apague | Fuerza (atletismo) |
| Bárbaro | Aguantar sin moverse mientras los velos te rodean y te hacen cosquillas | Constitución |
| Explorador | Encontrar la polilla de verdad entre diez polillas de humo | Sabiduría (percepción) |
| Pícaro | Quitarle un velo a Velina sin que suene la campanilla que lleva cosida | Destreza (juego de manos) |
| Mago | Leer las letras que arden dentro de la llama de Velina | Inteligencia (arcanos) |
| Clérigo | Bendecir una vela para que arda azul | Sabiduría (religión) |
| Druida | Convencer al búho de la colina de que se pose en tu brazo | Sabiduría (trato con animales) |
| Bardo | Cantar una canción sin que se apague ninguna vela (si cantas fuerte, se apagan) | Carisma (interpretación) |
| Monje | Caminar sobre las siete velas encendidas sin apagarlas ni quemarte | Destreza (acrobacias) |
| Paladín | Mirar a Velina a la llama y prometer en voz alta que diréis siempre la verdad | Carisma (persuasión) |

> [!DM]
> Deja que cada jugador **describa** cómo lo hace antes de tirar; si la descripción es muy buena, dale ventaja. Si hay dos héroes de la misma clase, el segundo elige otro reto de la tabla.

**Si superan la prueba:**

> Velina junta las manos y los velos se ponen en calma. «Buenas manos.» Luego se queda muy quieta, como escuchando algo que vosotros no oís. «Queda una cosa.»

## 5. Capítulo 3: la última prueba

Hay pelea **siempre**. Lo que cambia es cómo empieza y lo difícil que es.

### Si han superado las dos pruebas

> «La última prueba no es para vuestras cabezas ni para vuestras manos. Es para ver si os cuidáis entre vosotros.» Velina da una palmada. Las llamas de las velas saltan al suelo, crecen, y de cada una sale un duendecillo de cera con una mecha encendida en la cabeza. Os miran, sonríen… y atacan.

- **Enemigos:** una **candelilla por héroe**.
- Velina se queda mirando sin intervenir (si el círculo está encendido, dentro del círculo).
- Al terminar: «Bien. Os cubrís las espaldas.» Hace una reverencia, les da el regalo de su rama (Vela-guía u Ojo de Polilla) y se deshace en velos que el viento se lleva. **En la cera derretida queda la carta.**

### Si han fallado una prueba

> Velina se queda callada. Luego suspira, y su llama se hace pequeñita. «Qué lástima.» Y desaparece, sin más, como una vela que alguien sopla. En el silencio, las siete velas se encienden solas, sus llamas saltan al suelo y se convierten en duendes de cera. Detrás de ellos, la cera de todas las velas se junta, se estira y se levanta: una vela gigante, con brazos que gotean.

- **Enemigos:** una **candelilla por héroe** y el **Cirio Mayor**.
- No hay regalo de Velina, pero **la carta aparece igual** en los restos del Cirio Mayor.

> [!DM]
> Si fallan la **primera** prueba, ni siquiera llegan a hacer los retos de destreza. No pasa nada: saltaos el resto y empezad la pelea. Si quieres que los retos de clase no se pierdan, puedes usarlos **dentro** del combate: cada héroe puede intentar su reto una vez como acción, y si lo logra, una candelilla se esfuma.

### Combate: las candelillas

| Candelilla (cada una) | Valor |
|---|---|
| Defensa (CA) | 11 |
| Vidas (PG) | 5 |
| Ataque (chispa) | +3 a golpear, daño 1d4 + 1 (fuego) |
| **Se derrite** | Al llegar a 0 vidas se esfuma en humo dorado. No queda nada. |

| Cirio Mayor | Valor |
|---|---|
| Defensa (CA) | 12 |
| Vidas (PG) | 16 |
| Ataque (goterón) | +4 a golpear, daño 1d6 + 2 |
| **Cera pegajosa (cada 2 rondas)** | En vez de atacar, salpica a un héroe: salvación de Destreza **DC 11**. Si falla, tiene los pies pegados al suelo hasta el final de su siguiente turno. |

> [!REGLA]
> **¡Soplad!** Cualquier héroe puede usar su acción para soplar a una candelilla que tenga al lado: Constitución **DC 12**. Si lo logra, la candelilla pierde **3 vidas**. Contra el Cirio Mayor también vale, pero solo le quita 2.
>
> **Escalado.** *3 jugadores:* Cirio Mayor **12 vidas**. *5 jugadores:* Cirio Mayor **20 vidas** y la Cera pegajosa cada ronda.

### La carta en la cera

> Cuando cae el último enemigo, en el suelo solo queda un charco de cera dorada que se enfría. En el centro, seca y limpia, hay una carta doblada, cerrada con un sello de cera con forma de velo.

Lee la carta (o dásela impresa a un jugador para que la lea):

> *A los héroes que no son Silas:*
>
> *Habéis demostrado tener cabeza, manos y corazón. Tengo un recado para vosotros.*
>
> *Hace muchos años, un barco llamado* ***la Rosa de los Vientos*** *se hundió con un cofre que me pertenece. Dentro hay oro, y el oro será vuestro: es vuestra paga. Solo quiero una cosa que encontraréis envuelta en un velo. No la destapéis. Traédmela a esta farola.*
>
> *El mapa del barco está escondido. Para saber dónde, leed bien esto:*
>
> **A**ncla rota que muerde la arena,\
> **N**ariz de tortuga que mira la luna llena,\
> **C**amina del ancla a la tortuga sin parar,\
> **L**uego, desde la palmera, camina hacia el mar,\
> **A**llí donde se crucen, cava, y me vas a encontrar.
>
> *— La Dama de los Mil Velos*

> [!DM]
> No expliques el poema. Si preguntan qué hacer, di que es tarde y que lo pueden pensar con calma en la próxima sesión. **Aquí termina la sesión 1.** Pregunta qué les ha parecido Velina: ¿se fían de ella? Apunta lo que digan, te servirá para el final.

---

## Sesión 2 · El naufragio de la Rosa de los Vientos

## 6. Capítulo 4: ¿adónde vamos?

> [!DM]
> Empieza recordando la sesión anterior con una pregunta a cada jugador: «¿Qué es lo que más te acuerdas de Velina?». Luego relee el poema de la carta.

### Descifrar el poema

El poema tiene **dos secretos**:

1. **Adónde ir.** Las letras grandes del principio de cada línea forman la palabra **ANCLA**.
2. **Dónde cavar.** Las líneas dicen cómo encontrar el escondite cuando estén en la playa (ver «Las señales de la playa»).

> [!PISTA]
> Si no ven lo de las letras: Inteligencia (investigación) **DC 10**. «Las primeras letras son más grandes y más negras que las demás… como si estuvieran escritas dos veces.» Si sigue sin salir, que la letra A brille un momento con luz dorada.

Con la palabra ANCLA no basta: tienen que preguntar dónde hay un ancla. En el pueblo les dicen que pregunten en la costa, a medio día de camino, a la **Tía Marela**.

### La Tía Marela

> En el pueblo de la costa huele a sal y a sardinas. En el muelle, una mujer de pelo blanco remienda una red y grita a las gaviotas como si fueran sus nietas. «¿Un ancla? ¡Hay anclas a montones, criaturas! Pero un ancla que *muerde la arena*… esa es la **Playa del Ancla Rota**. Al lado de las rocas donde se hundió la Rosa de los Vientos. Nadie va por allí. Primero, porque hay **arpías**. Y segundo, porque hay **arpías**. ¿Lo he dicho dos veces? Pues imagínate.»

La Tía Marela les cuenta, si preguntan:

- **La marea.** «El barco está en las rocas. Con la marea baja se llega andando, saltando de piedra en piedra. Con la marea alta, ni lo intentéis.» Les dice que la marea baja empieza **mañana al amanecer**.
- **Las arpías.** «Cantan horrible, pero cuando cantan te dan ganas de ir hacia ellas. Les gusta todo lo que brilla. Y que les digas que cantan bien, aunque sea mentira.»
- **El barco.** «La Rosa de los Vientos. Dicen que el capitán guardaba un cofre que solo se abría con el sol. Tonterías de marineros.»

> [!DM]
> Si un héroe le compra algo o la ayuda con la red, la Tía Marela le regala un paquete de **pescado seco** «para el camino». (También lo encontrarán en la cocina del barco, C5; así tienen dos oportunidades.)

## 7. Capítulo 5: la Playa del Ancla Rota

> Al amanecer, la Playa del Ancla Rota está gris y tranquila. El mar se ha retirado y deja ver un camino de rocas negras que lleva hasta un barco enorme, tumbado de lado, con el mástil todavía de pie. En la arena hay un ancla de hierro partida por la mitad, clavada como si mordiera el suelo. Al fondo, en los acantilados, hay nidos enormes hechos de ramas, cuerdas y trozos de vela… y algo que brilla.

### Las arpías

Las arpías los ven en cuanto pisan la arena. Graznilda baja planeando hasta una roca y sus hermanas se quedan en el acantilado.

> Es medio mujer y medio pájaro, con plumas de color ceniza, un collar hecho de chapas, cucharas y botones, y unos ojos amarillos muy abiertos. Se aclara la garganta. «¡Visitantes! Qué suerte tenéis. Estáis a punto de escuchar la voz más bonita de toda la costa.» Y canta. Fatal. Fatal de verdad.

**Canto embelesador.** Cada héroe hace una salvación de Sabiduría **DC 11**. Si falla, da unos pasos bailando hacia Graznilda sin poder evitarlo (no le pasa nada más; es gracioso, no peligroso, mientras no haya pelea).

Los héroes pueden **hablar** o **luchar**. Deja que elijan.

#### Hablar con las arpías

Graznilda quiere dos cosas: **que la admiren** y **cosas que brillen**. Cualquiera de estas cosas la gana para el grupo:

| Qué hacen | Tirada |
|---|---|
| Decirle que canta precioso | Carisma (engaño) **DC 12**, o (persuasión) **DC 10** si alguien de verdad le encuentra algo bonito |
| Cantar con ella (si lo hace el Bardo, ventaja) | Carisma (interpretación) **DC 11** |
| Regalarle algo que brille (una moneda de oro, un anillo, una cuchara…) | Sin tirada. Cuanto más brille, más contenta |
| Enseñarle la Vela-guía o el Ojo de Polilla | Sin tirada, pero la querrá **para ella** y se enfadará si no se la dan |

**Si se hacen amigas**, Graznilda cuenta (con mucho teatro):

- «El cofre del capitán se cayó por el suelo de su camarote. ¡Cataplof! Cayó y cayó hasta el fondo del barco. Lo vi yo.»
- «En el fondo vive Pinzarrota. Un cangrejo gordísimo. Le chifla el pescado seco. Y morder.»
- «Los marineros de niebla todavía hacen la guardia. Solo obedecen al que manda desde el timón.»
- Y, en voz baja, la frase misteriosa: «¿La Dama? Ay, la Dama. A mi abuela también le prometió algo. Y se lo pagó, eso sí. Siempre paga. Lo que no sé es si eso es bueno.»

> [!DM]
> Si son amigas, Graznilda **no molesta** en el barco y vuelve al final para despedirse (ver «La vuelta de la arpía»).

#### Luchar con las arpías

> Graznilda grita ofendida. «¡Groseros! ¡Ingratos! ¡Hermanas!» Chirra y Pluma se lanzan desde el acantilado.

| Graznilda (arpía jefa) | Valor |
|---|---|
| Defensa (CA) | 11 |
| Vidas (PG) | 16 |
| Ataque (garras) | +3 a golpear, daño 1d6 + 1 |
| **Canto embelesador (rondas 1 y 3)** | En vez de atacar, canta: cada héroe hace salvación de Sabiduría **DC 11**. Si falla, pierde su movimiento y lo gasta en acercarse bailando a ella. |

| Chirra y Pluma (cada una) | Valor |
|---|---|
| Defensa (CA) | 11 |
| Vidas (PG) | 9 |
| Ataque (garras) | +3 a golpear, daño 1d4 + 1 |
| **Volar** | Pueden alejarse volando sin que las ataquen. |

> [!REGLA]
> **Huyen, no mueren.** Cuando una arpía llega a 0 vidas, sale volando, chillando y soltando plumas. Si cae Graznilda, sus hermanas huyen con ella. **Graznilda se guarda el rencor**: volverá al final (ver «La vuelta de la arpía»).
>
> **Escalado.** *3 jugadores:* solo bajan Graznilda y Chirra. *5 jugadores:* Graznilda **20 vidas** y canta también en la ronda 2.

### Las señales de la playa

Para encontrar el mapa enterrado hay que seguir el poema. Dibuja la playa en un folio (o con objetos sobre la mesa) con estas tres cosas separadas: **el ancla rota**, **una roca con forma de tortuga** y **una palmera torcida**, con el mar en un lado.

| Señal | Cómo la encuentran |
|---|---|
| El ancla rota | Se ve desde el principio |
| La roca-tortuga («nariz de tortuga que mira la luna») | Sabiduría (percepción) **DC 10**: una roca redonda con una «cabeza» que apunta al cielo |
| La palmera torcida | Sabiduría (percepción) **DC 10**, o la ven al subir a cualquier duna |

**La solución:** se traza una línea **del ancla a la tortuga** y otra **desde la palmera hacia el mar**. Donde se cruzan las dos líneas está el escondite.

> [!DM]
> Lo más divertido es que lo hagan **de verdad** sobre el folio: dales un lápiz o dos trozos de cuerda para marcar las líneas. Si cavan en otro sitio, dales una sorpresa de la tabla y que lo vuelvan a intentar.

| Si cavan en el sitio equivocado (1d6) |
|---|
| 1. Una bota vieja llena de agua. |
| 2. Un cangrejito que pellizca un dedo (1 de daño y muchas risas). |
| 3. Una botella vacía con un papel que dice «aquí no». |
| 4. Una moneda de cobre muy oxidada. |
| 5. Una concha enorme: si te la pones en la oreja, se oye a Graznilda cantar (fatal). |
| 6. Nada. Arena y más arena. |

**Cavar en el sitio correcto:** Fuerza (atletismo) **DC 8**, o sin tirada si cavan entre todos. Encuentran una **caja de madera** con una **botella** dentro. En la botella hay un papel enrollado: **el mapa del naufragio**.

## 8. Capítulo 6: el mapa del naufragio

El mapa es un dibujo del barco por dentro, con tres pisos (cubierta, camarotes y bodega). Junto al dibujo hay **una rosa de los vientos** y **dos mensajes en clave**.

### La rosa de los vientos del mapa

En cada punta de la rosa, en vez de letras, hay un dibujo:

| Punta | Dibujo |
|---|---|
| Este | Un sol que asoma por el mar (amanecer) |
| Sur | Un sol muy alto y redondo (mediodía) |
| Oeste | Un sol medio escondido, rojo (atardecer) |
| Norte | Una estrella sola (la noche) |

### Los mensajes en clave

La clave está escrita en el borde del mapa: **cada número es una letra** (A = 1, B = 2, C = 3…). Dales la tabla para que descifren.

| A | B | C | D | E | F | G | H | I | J | K | L | M | N |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |

| Ñ | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 |

| Mensaje en el mapa | Solución |
|---|---|
| 5-12 · 3-16-6-19-5 · 3-1-26-16 · 1-12 · 6-16-14-4-16 | **EL COFRE CAYO AL FONDO** |
| 20-9-7-22-5 · 1-12 · 20-16-12 | **SIGUE AL SOL** |

> [!PISTA]
> Para los más pequeños, que cada niño descifre una palabra. Si alguien se atasca: Inteligencia (investigación) **DC 10** y le dices una letra.

> [!DM]
> «El cofre cayó al fondo» les dice que el cofre **no** está en el camarote del capitán, sino en la **bodega (C9)**. «Sigue al sol» es la clave de la cerradura del cofre: el sol **sale** por el Este, a **mediodía** está en el Sur, se **pone** por el Oeste y luego llega la **noche** (Norte). En el mapa, además, hay una pluma dibujada en lo alto del mástil (la cofa, el nido de Graznilda) y un camino de piedras punteado desde la playa.

### Llegar al barco

Con la marea baja, el camino de rocas llega hasta el barco.

> [!REGLA]
> **El camino de rocas.** Cada héroe hace Destreza (acrobacias) **DC 10**. Si falla, resbala y cae al agua: 1 de daño y llega empapado (sin más consecuencias). El Monje y el Explorador pueden ayudar a otro (ventaja).

## 9. Capítulo 7: la Rosa de los Vientos (mazmorra)

Pon el **mapa del naufragio del kit**. Las zonas son las que trae marcadas (C1 a C9).

> El barco está tumbado de lado sobre las rocas, cubierto de algas y percebes. La madera cruje con cada ola. Huele a sal, a pescado y a algo muy viejo. En lo alto del mástil, en la cofa, hay un nido de ramas y trapos que brilla al sol.

> [!DM]
> Los héroes pueden ir en el orden que quieran. **Atajos hacia la bodega:** la escotilla grande de la cubierta (C1) o el agujero del camarote del capitán (C4 → C8 → C9). Si van directos a la bodega sin el pescado seco ni el diario, Pinzarrota será más difícil, pero se puede.

### C1 · Cubierta principal

> La cubierta está inclinada y resbaladiza. Hay cuerdas por todas partes, una escotilla enorme que baja a la bodega y una escalera de cuerda que sube por el mástil hasta la cofa.

- **Dos cangrejos gigantes** toman el sol junto a la escotilla. Atacan si alguien se acerca a menos de 2 casillas.
- **La cofa (nido de Graznilda):** se sube con Fuerza (atletismo) **DC 10**. Hay chapas, cucharas, botones y **3 PO**. Si se llevan algo y Graznilda no es su amiga, volverá enfadada al final. Si es su amiga y lo cogen, también se enfada.
- **La escotilla:** baja a la bodega (C9) por una escalera podrida. Destreza **DC 12** para bajar sin caer (si fallan, caen al agua de la bodega: 1d4 de daño).

| Cangrejo gigante (cada uno) | Valor |
|---|---|
| Defensa (CA) | 15 |
| Vidas (PG) | 8 |
| Ataque (pinza) | +3 a golpear, daño 1d6 + 1 |

> [!REGLA]
> **Escalado.** *3 jugadores:* un solo cangrejo. *5 jugadores:* tres cangrejos.

### C2 · Castillo de proa

> Una plataforma elevada en la punta del barco. Aquí hay una ballesta gigante, oxidada, con la cuerda rota.

- **Reparar la ballesta:** Inteligencia **DC 13** (con herramientas o con una cuerda del barco, ventaja). Si lo logran, tiene **un disparo**: +5 a golpear, 2d6 de daño. Sirve mucho si Graznilda vuelve enfadada: **solo con verla apuntándole, ella huye**.

### C3 · Alcázar (el timón)

> En la parte de atrás, sobre una plataforma, está el timón del barco, todavía entero. Al tocarlo, gira solo un poquito… y desde algún sitio debajo de vosotros llega un ruido de pasos.

- **Los marineros de niebla obedecen al que manda desde el timón.** Si un héroe se pone al timón y da una orden de capitán («¡Fin de la guardia, marineros!», «¡Todos a descansar!»), tira Carisma (persuasión o intimidación) **DC 12**. Si lo logra, los marineros del camarote (C4) **saludan, sonríen y se deshacen en espuma** sin pelear.
- **Si mueven el timón de golpe o lo tiran**, el ruido despierta a los marineros: estarán esperando con los puños preparados en C4.

### C4 · Camarote del capitán

> La puerta está atrancada por dentro con una barra de madera medio podrida.

- **Abrir:** Fuerza (atletismo) **DC 12** para romper la barra, o Destreza (juego de manos) **DC 12** con algo fino por la rendija para levantarla.
- **Dentro hay dos marineros de niebla** (salvo que los hayan despedido desde el timón), haciendo guardia junto a la cama.
- **El agujero:** junto a la cama hay un agujero enorme en el suelo. Se ve el agua de abajo (C8) y, más abajo todavía, oscuridad (C9). Por aquí cayó el cofre.
- **El escritorio:** 30 PO en un cajón y el **Diario del capitán**.

| Marinero de niebla (cada uno) | Valor |
|---|---|
| Defensa (CA) | 10 |
| Vidas (PG) | 9 |
| Ataque (golpe helado) | +3 a golpear, daño 1d6 |
| **Espuma** | Al llegar a 0 vidas se deshace en espuma de mar con un suspiro. |

**Examinar el Diario del capitán** · Inteligencia (investigación) **DC 10**

> La mayoría de las páginas están borrosas por el agua, pero la última se lee bien: «Mi cofre no se abre con llave. Se abre con un día entero de sol: desde que nace hasta que se va a dormir. Quien no sepa por dónde camina el sol, que no toque mi cofre.»

**Si falla:** solo se lee «… un día entero de sol…». (Les vale si ya descifraron «Sigue al sol» en el mapa.)

### C5 · Cocina

> Una cocina estrecha con ollas colgadas y un fogón de hierro. Una olla sigue haciendo «blup, blup» aunque no hay fuego debajo.

- **La olla que burbujea:** dentro solo hay agua de mar y un pececito muy enfadado. Si lo devuelven al mar, el héroe tiene **ventaja** en su siguiente tirada (¡buena suerte de marinero!).
- **Pescado seco:** en una caja que no se ha mojado. Sirve para **calmar a Pinzarrota** en la bodega.

### C6 · Camarotes de la tripulación

> Hamacas rotas colgando, baúles volcados y ropa de marinero tirada por el suelo.

- **Tabla podrida (trampa):** Sabiduría (percepción) **DC 12** para verla. Si nadie la ve, el primero que pase hace Destreza **DC 11**; si falla, cae a la cubierta inferior (C8): 1d4 de daño y chapuzón.
- **En un baúl:** un **silbato de contramaestre**. Si se sopla al timón, la tirada para despedir a los marineros de niebla tiene ventaja.

### C7 · Comedor

> Una mesa larga, todavía puesta, con platos de lata y vasos llenos de agua salada. En la cabecera hay un marinero de niebla sentado, solo, con la cabeza apoyada en una mano.

- **Este marinero no ataca.** Está triste porque nadie brinda con él desde que se hundió el barco. Si un héroe se sienta y brinda con él (o le canta una canción de marineros), sonríe y dice: «El cofre está con el cangrejo gordo. Dadle de comer y os dejará en paz. Y cuidado con lo que lleve el velo… el capitán nunca quiso mirarlo». Después se deshace en espuma, contento.
- Si lo atacan, se deshace sin pelear y no dice nada.

### C8 · Cubierta inferior

> El agua os llega por las rodillas. Está fría y se mueven cosas pequeñas entre vuestras piernas: peces plateados que huyen al veros. Arriba hay un agujero en el techo, y en el suelo otro igual, por el que se ve la oscuridad de la bodega.

- **Terreno difícil:** con el agua, cada casilla cuenta doble para moverse.
- **Bajar por el agujero a la bodega:** Destreza **DC 10** con una cuerda, o saltar al agua de abajo (1d4 de daño y chapuzón).

### C9 · Bodega: Pinzarrota y el cofre

> La bodega está casi a oscuras. Por una brecha del casco entra un rayito de luz verde del mar. Hay barriles podridos, redes, cadenas… y, en el centro, una montaña de caparazón cubierta de algas que sube y baja, sube y baja. Está roncando. Debajo de la montaña asoma una esquina de un cofre con una rosa de los vientos de bronce en la tapa.

> [!DM]
> Si llevan la Vela-guía o el Ojo de Polilla, que los usen aquí: con luz, la escena se ve mucho mejor y tienen ventaja para moverse sin despertar a Pinzarrota.

**Pinzarrota está dormido encima del cofre.** Opciones:

| Qué hacen | Qué pasa |
|---|---|
| Ofrecerle el **pescado seco** | Pinzarrota se despierta, huele, hace «clac, clac» feliz, se aparta a comer en un rincón y **deja el cofre**. No hace falta tirada |
| Calmarlo sin comida | Sabiduría (trato con animales) **DC 13**. Si lo logran, se aparta medio dormido |
| Mover el cofre sin despertarlo | Destreza (sigilo) **DC 14** para todo el grupo (basta con que la mitad lo logre) |
| Atacar, o si fallan lo anterior | Combate |

| Pinzarrota | Valor |
|---|---|
| Defensa (CA) | 15 |
| Vidas (PG) | 26 |
| Ataque (pinza) | +4 a golpear, daño 1d8 + 2 |
| **Agarre** | Si acierta con la pinza, el héroe queda atrapado. Para soltarse: Fuerza (atletismo) o Destreza (acrobacias) **DC 12** como acción. |
| **Pescado seco** | Si en pleno combate alguien le lanza el pescado seco (acción), Pinzarrota deja de luchar y se va a comer. |

> [!REGLA]
> **Escalado.** *3 jugadores:* **20 vidas**. *5 jugadores:* **34 vidas**, y el Agarre no le impide atacar con la otra pinza (+4, 1d6).
>
> **Pinzarrota no muere:** a 0 vidas se mete por la brecha del casco y se va al mar, ofendidísimo.

### El cofre de la Rosa de los Vientos

> El cofre es pesado, de madera negra con remaches de bronce. No tiene cerradura. En la tapa hay una rosa de los vientos con cuatro puntas que se pueden apretar como botones.

**Se abre apretando las puntas en el orden del sol:** **Este → Sur → Oeste → Norte** (amanecer, mediodía, atardecer, noche).

> [!REGLA]
> **Si se equivocan:** del cofre sale un chorro de agua salada en la cara del que ha apretado (sin daño, pero queda empapado) y hay que empezar otra vez. Si se atascan, que vuelvan a mirar los dibujos de la rosa del mapa.

> Cuando apretáis la estrella del Norte, la rosa de bronce gira sola, despacio, y se oye un «clic» muy suave. La tapa se levanta.

**Dentro del cofre:**

- **150 PO** (la paga prometida por la Dama) y una bolsita de perlas que vale **50 PO** más.
- **Dos pociones de curación.**
- **La Brújula de la Rosa:** su aguja no señala el norte, sino **lo que más deseas** en este momento. Una vez por sesión, quien la lleve tiene ventaja en una tirada para orientarse o para encontrar algo.
- **Un objeto envuelto en un velo dorado**, atado con un cordón. Tiene una etiqueta: *«Para la Dama. No lo destapéis.»*

> [!DM]
> **El objeto del velo es un espejo de mano** de plata, pero los héroes no deberían saberlo salvo que lo destapen. Si lo palpan a través del velo, notan algo plano, frío y con mango.
>
> **Si lo destapan** (es su decisión): ven su propio reflejo, pero **el reflejo tarda un segundo de más en moverse**, y luego les guiña un ojo. Después el espejo se empaña y ya no refleja nada. No pasa nada más… de momento. Apúntalo: es para la próxima aventura.

**¡Suben a nivel 3!** Al abrir el cofre.

### La vuelta de la arpía

Cuando salen a la cubierta (C1) con el cofre:

- **Si Graznilda es su enemiga o le han robado del nido:** aterriza en la cubierta con un golpe que hace temblar el barco. Viene sola y con la mitad de sus vidas (o con 10 si no lucharon antes). Quiere **algo que brille del cofre**. Pueden darle algo (se va contenta), asustarla con la ballesta reparada (huye al momento) o luchar.
- **Si Graznilda es su amiga:** baja a despedirse, mira el paquete del velo, se pone muy seria y dice: «Mi abuela entregó una cosa así a la Dama. Y la Dama le pagó. Siempre paga». Luego les canta una canción de despedida. Fatal, pero con mucho cariño.

> [!DM]
> Avísales de que la marea empieza a subir: tienen que volver por el camino de rocas (Destreza **DC 8**, más fácil que a la ida).

## 10. Capítulo 8: la decisión del velo

> Esa misma noche, de vuelta en el Valle Verde, veis la farola de la colina brillando dorada como siempre. Pero esta vez, cuando os acercáis, a sus pies hay una sola vela, ya encendida, y junto a ella una bandeja de plata vacía. Ni rastro de Velina. Solo el viento, y la llama, que no tiembla.

Los héroes deciden qué hacer con el objeto del velo:

- **Lo dejan en la bandeja:** la vela se apaga de golpe. Cuando vuelve a encenderse sola, el paquete ya no está y en la bandeja hay una bolsa con **50 PO** más y una tarjeta: *«Siempre pago. Os volveré a llamar. — D.»* La farola se apaga **para siempre**.
- **Se lo quedan:** no pasa nada. La farola sigue encendida. Pero esa noche, todos los héroes sueñan con una habitación llena de velos y una voz que dice: *«Os lo podéis quedar. Por ahora.»*
- **Lo destapan delante de la farola:** la llama de la farola se pone de color azul y se oye un suspiro muy largo. Luego vuelve a ser dorada. Velina aparece un momento a lo lejos, hace una reverencia y desaparece.

> [!DM]
> No hay respuesta buena ni mala: cualquier opción abre la siguiente aventura. Pregunta a cada niño **por qué** ha elegido eso. Y apunta quién se ha fiado y quién no.

### Cierre de la sesión

> Fliflas tendrá que componer otra estrofa: la de los héroes que hablaron con una mensajera de velos, que hicieron amigas (o enemigas) a unas arpías que cantan fatal, que descifraron un mapa en una botella y que abrieron el cofre de un capitán siguiendo el camino del sol. Vuestros héroes ya son de nivel 3. Y en algún lugar, alguien con mil velos sabe vuestros nombres.

> [!DM]
> Pregunta qué parte les ha gustado más y qué personaje querrían volver a ver. Las próximas partidas se cuelgan en **gremio.lamaltesa.dev**.

## Pendiente (material)

- Portada (`portada.jpg`) y retratos de Velina, Graznilda y Pinzarrota.
- Carta de la Dama imprimible (con el poema ANCLA y el sello de velo).
- Mapa en la botella imprimible: el barco en tres pisos, la rosa de los vientos con los cuatro soles y los dos mensajes en números.
- Hoja de la playa para el folio (ancla, roca-tortuga y palmera) y cartas de objeto: Vela-guía, Ojo de Polilla, Brújula de la Rosa, Diario del capitán, Pescado seco y el paquete del velo.
- Música por escena: colina de noche, playa con gaviotas, barco que cruje y bodega.
