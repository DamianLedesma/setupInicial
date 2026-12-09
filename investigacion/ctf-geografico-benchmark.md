# CTF geográfico multijugador (Android + Wear OS): investigación de mercado y benchmarking

*Fecha: 8 de diciembre de 2026. La investigación se hizo en inglés sobre tiendas de apps, webs oficiales, prensa del sector, wikis y comunidades.*

> **Anexo:** público adolescente, pilla-pilla, escondite, agar.io y la acción del *Sello* en [modos-de-juego-chavales.md](modos-de-juego-chavales.md).

> **Cómo leer este documento.** Lo que viene de fuentes lleva su enlace en la sección final. Lo marcado como **[Análisis]** es mi interpretación o una propuesta de diseño. Los buscadores casi nunca devolvieron hilos de Reddit directamente: la opinión de los jugadores se sacó de prensa que cita Reddit, foros oficiales, reseñas de tiendas y blogs. Hay pocas cifras públicas de jugadores; las que aparecen están citadas.

---

## 1. Resumen ejecutivo

1. **El hueco existe, pero está acotado.** Los juegos con más historial (Ingress, Pokémon GO) usan **facciones fijas** (2 o 3 colores). Los juegos de **equipos creados por usuarios** (TGNG, KYRO, BloodRivals, Orna con sus reinos) son pequeños o tratan el territorio como algo secundario. Ninguno combina bien estas cuatro cosas: **equipos creados por el usuario que crecen y se consolidan**, **territorio persistente con banderas**, **alianzas formales y combates**, y una **capa de lore y calendario en vivo** como la de Ingress.
2. **El reloj es un diferenciador real.** No encontré ningún juego de territorio relevante que se juegue en serio desde Wear OS. Pokémon GO llegó a cerrar su app de Apple Watch en 2019. Los juegos de correr para conquistar (INTVL, KYRO) se sincronizan con Strava o Garmin, pero no tienen el reloj como mando del juego.
3. **Matiz importante sobre la realidad aumentada:** un reloj Wear OS **no tiene cámara**, así que la AR tiene que ir en el móvil. **[Análisis]** El reloj es el **radar y el mando de captura** (vibración al entrar en una zona, Tile con el estado del equipo, captura sin sacar el móvil) y el móvil es la **lente AR** (ver la bandera, los asedios y el lore anclados al lugar real).
4. **Los mayores riesgos no son técnicos:** (a) **arranque en frío y densidad**, porque un mapa vacío mata el juego y el jugador rural queda en desventaja; (b) **efecto bola de nieve**, porque si el equipo grande se lo lleva todo, el resto abandona; (c) **seguridad física y legal**, con casos de invasión de propiedad privada (demanda colectiva contra Pokémon GO), menores y ubicación precisa, y enfrentamientos en persona; (d) **trampas de GPS** (*spoofing*); (e) **coste de los eventos en vivo**: Ingress no celebrará *Anomalies* en el cuarto trimestre de 2026.
5. **Recomendación [Análisis]:** el diseño que más encaja con tu idea es un modelo híbrido: **clanes creados por usuarios** + **3 "Corrientes" de temporada** a las que se adhieren las alianzas. Las Corrientes dan narrativa global y bandos claros sin quitar libertad para fundar equipos. El territorio se organiza en una **rejilla hexagonal** que cubre todo el mapa (como RunStrict o TGNG) y las **banderas** se ponen en lugares curados (como los portales de Ingress o las zonas de Turf). El mantenimiento del territorio cuesta más cuanto más se tiene, y hay **temporadas** con reinicio parcial (como las rondas de Turf).

---

## 2. Mapa del mercado

| Categoría | Juegos de referencia | Qué aporta a tu idea |
|---|---|---|
| **Territorio con facciones fijas (el modelo de referencia)** | Ingress | Portales, enlaces y campos; lore transmedia; eventos presenciales (*Anomalies*, *Mission Days*, *First Saturday* y *Second Sunday*); comunidad muy coordinada |
| **Juegos GPS masivos con equipos de color** | Pokémon GO, Monster Hunter Now, Pikmin Bloom | Escala, monetización, eventos (GO Fest), problema rural documentado |
| **Zonas fijas con rondas mensuales** | Turf (Suecia) | Rondas de unos 30 días que reinician zonas y puntos pero conservan el rango vitalicio |
| **Clanes con niveles mensuales** | Munzee (*Clan Wars*, renombrado *Gauntlet Games* en abril de 2026) | Clanes de 1 a 10 personas, objetivos individuales y de clan, insignia solo si sube todo el clan |
| **RPG GPS con reinos y PvP territorial** | Orna (*Kingdoms*, *Conqueror's Guild* desde octubre de 2024) | Gremios o reinos, guerras de reinos, raids, territorio PvP real |
| **Correr para conquistar** | INTVL, KYRO, RunStrict, Territory Conquest, RunWar, Run An Empire | El territorio lo dibuja el recorrido (un bucle o hexágonos); se volvió viral en TikTok a finales de 2024; clubes o equipos de color; temporadas que reinician |
| **Territorio por celdas con equipos libres** | TGNG, TerriGo, Takeover Game, IRL Nations | Rejilla de celdas (TGNG: unos 100 × 50 m), equipos sin límite de tamaño; muy pocos jugadores |
| **Estrategia urbana con edificios** | BloodRivals, Turf Wars (2011), Parallel Kingdom | Edificios que se mejoran, un campeón que defiende, periodos de puntuación llamados *reigns* |
| **4X móvil (no GPS) como referencia de alianzas** | Rise of Kingdoms (KvK), Lords Mobile | Banderas de alianza contiguas, territorio que produce recursos, temporadas de reino contra reino |
| **Narrativa con wearables** | Zombies, Run! | Historias en audio mientras corres; versión para Apple Watch (el soporte para Wear OS es contradictorio según la fuente) |

Juego que **no pude verificar:** *Tripwire Recon* (marzo de 2026, Nueva Orleans, 4 facciones). Solo aparece en una lista comercial y la búsqueda directa no lo encontró.

---

## 3. Fichas de los competidores clave

### 3.1 Ingress (Niantic Spatial): el modelo más cercano a tu idea
- **Mecánica:** dos facciones fijas (Enlightened y Resistance) capturan portales en lugares reales y los enlazan para crear campos. La prensa lo describe como un "capture the flag" o un Risk jugado sobre el mundo real.
- **Lore:** es el más trabajado del género. Un think-tank ficticio, el Niantic Project, estudia la Materia Exótica (XM). La historia se cuenta con blogs de personajes, filtraciones de "intel", vídeos (*Dunraven Project*) y el hub *Ingress Investigate*. Los jugadores investigan el misterio como en un ARG.
- **Calendario:** *First Saturday* y *Second Sunday* cada mes; *Mission Days* trimestrales; *Shard Storms* de fin de semana, que dan puntos de temporada cuando los fragmentos viajan por los enlaces de una facción; *Anomalies* con operaciones (*Urban Ops* y *Stealth Ops*) en franjas horarias fijas y puntos de temporada. Hay series temáticas como Apollo y Orion.
- **Estado en 2026:** Niantic conservó Ingress al vender sus juegos y hoy lo gestiona Niantic Spatial. La comunidad informa de que **no habrá Anomalies en el cuarto trimestre de 2026** y se queja de que el nuevo formato hace irrelevante que un grupo pequeño pueda ganar por estrategia a uno grande. En un evento de diciembre de 2024 se contaron menos de 200 agentes en la sede principal. No hay cifra pública de jugadores.
- **Antitrampas:** política de tres avisos (aviso, suspensión de unos 30 días y baja definitiva). Falsear la ubicación está prohibido. Niantic sancionó a más de 5 millones de cuentas entre sus juegos desde 2020.
- **Lección [Análisis]:** el lore y los eventos fidelizan durante más de 10 años, pero las facciones binarias fijas dejan sin espacio la idea de "mi equipo". Además, los eventos presenciales grandes son caros de sostener.

### 3.2 Pokémon GO (Scopely): escala y avisos
- **Cifras:** más de 1.000 millones de dólares de ingresos en 2025 según Scopely (unos 745 millones solo en tiendas según AppMagic); unos 20 millones de jugadores semanales y unos 10 millones diarios en marzo de 2025; más de 9.000 millones acumulados en su décimo aniversario.
- **Contexto:** Scopely compró la división de juegos de Niantic por 3.500 millones de dólares en 2025. Monster Hunter Now suma 270,9 millones acumulados a septiembre de 2025 y Pikmin Bloom superó los 100 millones en diciembre de 2025.
- **Problemas:** hay quejas persistentes de los **jugadores rurales**, que tienen menos paradas y gimnasios, y las incursiones presenciales favorecen a ciudades y grupos grandes. La comunidad también protesta por gimnasios acaparados, *spoofing* y cuentas múltiples.
- **Legal:** la demanda colectiva por **invasión de propiedad privada** tuvo un acuerdo propuesto: quitar objetos de propiedades privadas, un radio de 40 m alrededor de viviendas unifamiliares y respuesta a quejas en 15 días. En abril de 2019 un juez federal se negó a aprobarlo y no encontré el desenlace final.
- **Wearables:** cerró su app de Apple Watch en 2019 para centrarse en Adventure Sync, que lee datos de Apple Health y Google Fit.

### 3.3 Turf (Suecia): el modelo de rondas
- Zonas fijas propuestas por los jugadores y aprobadas por el equipo del juego; para capturarlas hay que quedarse un rato dentro. Algunos jugadores se quejan de esa aprobación previa.
- **Ronda de unos 30 días:** al terminar, todas las zonas vuelven a neutrales y los puntos de la ronda se ponen a cero, pero el total vitalicio y el rango se conservan. El motivo declarado es dar a todos un nuevo comienzo justo.
- Hay *winner zones* para el primero de la ronda y eventos presenciales (*Bonanza*). En febrero de 2026 iba por la ronda 188 y en 2015 ya tenía 18.455 zonas en Suecia.
- **Lección [Análisis]:** el reinicio periódico es un antídoto probado contra la bola de nieve; el rango vitalicio protege la sensación de progreso.

### 3.4 Munzee: clanes con niveles mensuales
- Los clanes, de 1 a 10 personas, compiten cada mes por subir de nivel (6 niveles desde 2023). Cada nivel combina objetivos individuales y de clan, y la insignia solo se gana si el clan entero llega. Algunos niveles altos han sido solo para miembros de pago.
- En abril de 2026 *Clan Wars* pasó a llamarse **Gauntlet Games** con un enfoque más **cooperativo**, aunque la mecánica no cambia.
- **Lección [Análisis]:** los objetivos de clan medidos por porcentaje de cumplimiento, no por volumen bruto, permiten que un clan pequeño y activo compita. Esto encaja con tu idea de que los grupos "se consolidan".

### 3.5 Orna: RPG GPS con reinos
- Reinos (gremios) desde 2018, con reclamación de tierra y oro; *Kingdom Wars*, raids y PvP diario. En octubre de 2024 añadió la **Conqueror's Guild**, un PvP territorial en el mundo real.
- 4,7 sobre 5 en la App Store de EE. UU. con unas 1.100 valoraciones. Las reseñas destacan la profundidad del juego y señalan que se puede jugar mucho sin salir de casa.
- **Lección [Análisis]:** los sistemas de RPG retienen, pero diluyen la idea de "salir a capturar". Si el juego es demasiado jugable desde el sofá, el territorio pierde sentido.

### 3.6 Correr para conquistar (INTVL, KYRO, RunStrict y similares): la ola reciente
- **INTVL:** viral en TikTok a finales de 2024 (se describe como Snake o Risk jugado en tu barrio); se sincroniza con Strava y tiene competiciones mensuales con premios por km² capturado.
- **KYRO** (Corea, enero de 2026): dice tener más de 100.000 corredores en Corea y Japón a julio de 2026; tiene clubes que roban y defienden territorio y se sincroniza con Garmin y Suunto.
- **RunStrict:** hexágonos, 3 equipos de color y temporadas que reinician el territorio.
- **Otros:** Territory Conquest y RunWar (bucles cerrados) y Run An Empire.
- **Problema común:** el GPS en segundo plano gasta mucha batería.
- **Lección [Análisis]:** demuestra que hay demanda de **territorio y ejercicio** y de **clubes**, y es el público natural de Wear OS. Pero son apps de fitness con una capa de juego: casi no tienen lore, banderas, combates tácticos ni alianzas. **Ese es tu hueco.**

### 3.7 Juegos pequeños de celdas o edificios (TGNG, TerriGo, Takeover, BloodRivals, IRL Nations)
- **TGNG:** celdas de unos 100 × 50 m, equipos sin límite, sin anuncios; solo 2 valoraciones en la App Store de EE. UU.
- **TerriGo:** exige conexión y ubicación continuas; tiene reseñas mixtas y respuestas poco amables del desarrollador.
- **BloodRivals:** edificios reales que se convierten en tiendas o gimnasios, un campeón (*BloodFighter*) que defiende, puntuación por patrimonio y periodos de puntuación llamados *reigns*.
- **Lección [Análisis]:** la mecánica no basta. Sin masa crítica local y sin un motivo social o narrativo, estos juegos no despegan.

### 3.8 Fracasos instructivos
- **Harry Potter: Wizards Unite** cerró en menos de 3 años; su CEO lo calificó de "mediocre".
- **Catan: World Explorers** cerró tras un año de lanzamiento limitado porque costaba adaptar el diseño a un MMO.
- La prensa del sector resume que, fuera de Pokémon GO, a los juegos de ubicación les cuesta mucho despegar.
- **Lección [Análisis]:** una licencia famosa no salva un bucle de juego débil. El bucle diario (salir, capturar, ver el cambio en el mapa, notificar al equipo) tiene que funcionar sin lore.

---

## 4. Lo que dicen los jugadores: problemas recurrentes

| Problema | Evidencia | Implicación para tu diseño [Análisis] |
|---|---|---|
| **Desigualdad entre ciudad y campo** | Quejas rurales en Pokémon GO; foro de Wayfarer ("Support all players equal") | Hexágonos en todas partes y puntuación por *actividad relativa* a la densidad local; zonas rurales de mayor tamaño |
| **El grande arrasa** | Quejas en Ingress de que los grupos pequeños ya no ganan por estrategia; acaparamiento de gimnasios | Coste de mantenimiento creciente, rendimientos decrecientes y bonificaciones por "golpe táctico" |
| **Spoofing y multicuentas** | Más de 5 millones de sanciones de Niantic; Ingress lo trata como trampa grave | Validación de ubicación en el servidor (velocidad y saltos), comprobación de integridad del dispositivo y del reloj, sanciones escalonadas, denuncia rápida |
| **Batería** | Advertencia común en las apps de correr | Captura por geovalla y ráfagas de GPS, no seguimiento continuo; en Wear OS, usar el GPS del móvil cuando sea posible |
| **Toxicidad** | Encuesta de Unity: el 67 % abandona un juego por conductas tóxicas | Chat por equipo moderado, sin chat global anónimo y herramientas de líder |
| **Zonas o puntos que requieren aprobación** | Quejas en Turf | Hexágonos automáticos para el territorio; solo las banderas especiales requieren curación |
| **Eventos presenciales caros e irregulares** | Ingress no tendrá Anomalies en el cuarto trimestre de 2026 | Eventos **locales autoorganizados** con herramientas para líderes de clan y pocos eventos oficiales |

---

## 5. Matriz de benchmarking

Leyenda: ✅ sí o fuerte · 🟡 parcial · ❌ no o no consta

| Característica | Ingress | Pokémon GO | Orna | Turf | Munzee | INTVL/KYRO/RunStrict | TGNG/TerriGo | BloodRivals | **Tu idea** |
|---|---|---|---|---|---|---|---|---|---|
| Equipos **creados por usuarios** | ❌ (2 fijos) | ❌ (3 fijos) | ✅ reinos | ❌ (individual) | ✅ clanes (≤10) | 🟡 clubes (KYRO) / colores | ✅ | ✅ | ✅ |
| Equipos que **crecen o suben de nivel** | ❌ | ❌ | 🟡 | ❌ | ✅ mensual | ❌ | ❌ | 🟡 | ✅ **núcleo** |
| Territorio persistente | ✅ | 🟡 (gimnasios) | 🟡 | 🟡 (ronda de 30 días) | ❌ | 🟡 (temporadas) | ✅ | ✅ | ✅ con temporadas |
| Banderas o puntos capturables | ✅ portales | ✅ gimnasios | 🟡 | ✅ zonas | ✅ munzees | ❌ | ❌ | ✅ edificios | ✅ |
| Combates PvP | 🟡 indirecto | 🟡 gimnasios | ✅ | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ |
| **Alianzas formales** | ❌ (implícitas) | ❌ | 🟡 | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ **hueco** |
| Lore profundo | ✅✅ | 🟡 (licencia) | ✅ | ❌ | ❌ | ❌ | ❌ | 🟡 | ✅ |
| Calendario en vivo | ✅✅ | ✅✅ | ✅ | ✅ | ✅ | 🟡 | ❌ | 🟡 | ✅ |
| AR en el móvil | 🟡 | ✅ | ❌ | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ |
| **Juego real en Wear OS** | ❌ | ❌ (Apple Watch cerrado en 2019) | ❌ no consta | ❌ no consta | ❌ no consta | 🟡 sincronización de workouts | ❌ | ❌ | ✅ **hueco** |

**Conclusión [Análisis]:** tu propuesta se diferencia en tres frentes a la vez: **equipos que se consolidan**, **alianzas formales** y **reloj como mando**. Ingress y Pokémon GO te ganan en lore, eventos y escala; INTVL y KYRO en adopción entre corredores. La estrategia razonable es **tomar el bucle físico de los juegos de correr, la profundidad de lore y calendario de Ingress y los niveles de clan de Munzee**, y añadir alianzas y el reloj.

---

## 6. Superestructura propuesta [Análisis]

Todo lo que sigue es propuesta de diseño, inspirada en los patrones anteriores pero original.

### 6.1 Lore: "La Malla"
- **Premisa:** bajo las ciudades corre la *Malla*, una red de energía que solo se ve con el visor AR del móvil y se nota en el pulso del reloj. Brota en *Nodos* (lugares con historia: plazas, monumentos, miradores) y fluye por las calles. Quien sostiene una zona "afina" la Malla de ese trozo de ciudad.
- **Tres Corrientes** (los bandos de cada temporada; los clanes se adhieren a una):
  - **Raíz:** conservar y proteger. Se favorece la defensa y el mantenimiento.
  - **Chispa:** expandir y conectar. Se favorecen los enlaces y la velocidad.
  - **Eco:** descubrir y descifrar. Se favorecen la exploración, las misiones de lore y los nodos ocultos.
- **Cómo se cuenta la historia** (formato de Ingress adaptado): capítulos por temporada con "señales" (audios cortos que se escuchan en el reloj mientras caminas, al estilo de Zombies, Run!), fragmentos que se desbloquean capturando nodos concretos y un tablero comunitario de investigación. **El resultado de la temporada cambia el canon:** la Corriente ganadora decide el siguiente capítulo.
- **Por qué funciona:** las Corrientes dan un "nosotros contra ellos" global sin quitar a los usuarios la libertad de fundar clanes. Las alianzas tienen sentido narrativo y no solo táctico.

### 6.2 Estructura social: del grupo a la federación

| Nivel | Tamaño orientativo | Cómo se llega | Qué desbloquea |
|---|---|---|---|
| **Cuadrilla** | 2–5 | Cualquier usuario la crea | Chat, emblema básico, capturar hexágonos |
| **Clan** | 6–25 | Puntos de clan y miembros activos (no totales) | Plantar **banderas**, tesoro común, roles (líder, estratega, explorador) |
| **Casa** | 26–60 | Mantener territorio durante X semanas y completar el nivel mensual de clan | Fortalezas, asedios, adherirse a una Corriente con voto |
| **Federación** (alianza) | 2–4 Casas o clanes | Pacto firmado por los líderes | Territorio compartido, asedios conjuntos, objetivos de federación |

- **Consolidación** (como pides): la reputación del clan sube con la **actividad sostenida**, la **retención de miembros** y el territorio mantenido, no solo con su tamaño. Para competir con un clan de 60, uno de 15 muy activo cuenta con el porcentaje de miembros activos, al estilo de Munzee.
- **Límites para evitar monopolios:** tamaño máximo por nivel, número máximo de Federaciones por Corriente, un periodo de espera para cambiar de clan y una **penalización por traición** (romper un pacto en plena temporada cuesta reputación y bloquea pactos nuevos durante un tiempo).

### 6.3 Territorio y banderas
- **Rejilla hexagonal** (por ejemplo, H3 a resolución 9, unos 0,1 km² por celda) que cubre todo el mapa. Capturas un hexágono **pasando un tiempo dentro** (como Turf), **recorriendo su perímetro** (como INTVL) o con un minijuego AR breve.
- **Banderas:** puntos especiales sobre Nodos curados. Solo los Clanes o niveles superiores pueden plantarlas. Una bandera **irradia control** a los hexágonos cercanos y es el **objetivo de los asedios**.
- **Fortalezas:** 3 banderas enlazadas forman un triángulo que protege el área (homenaje a los campos de Ingress, pero ligado a la Casa).
- **Mantenimiento:** el coste diario crece más rápido que el territorio (por ejemplo, `coste = hexágonos^1,3`). Un imperio grande necesita muchos miembros activos y, si no los tiene, se degrada.
- **Ajuste por densidad:** en zonas rurales los hexágonos son más grandes (resolución 8) y los Nodos se generan con mayor separación, para que haya contenido en todas partes.
- **Zonas excluidas:** colegios, hospitales, viviendas privadas (con radio de exclusión y formulario de baja para propietarios), vías rápidas y cuarteles.

### 6.4 Combates
- **Asíncrono por defecto, por seguridad:** nunca se muestra la posición en tiempo real de los rivales. Un asedio se **declara** (con 24 h de aviso) y luego hay una **ventana de batalla** (por ejemplo, el sábado de 10:00 a 13:00, como las Ops de Ingress), durante la cual cada bando suma acciones en los hexágonos y banderas del área.
- **Escaramuzas AR:** al llegar a una bandera rival, un minijuego AR corto (romper un escudo, apuntar a nodos que flotan). Su resultado se suma al asedio. **No hay contacto físico ni carreras entre personas.**
- **Roles y habilidades por Corriente:** Raíz refuerza los escudos, Chispa enlaza más lejos, Eco revela banderas ocultas. Así se consigue profundidad táctica sin "pagar para ganar".
- **Bonificaciones tácticas** para que el pequeño pueda ganar al grande: atacar la bandera del clan dominante de la zona da un multiplicador, y defender en inferioridad numérica otorga escudo extra.

### 6.5 Calendario

| Ritmo | Qué pasa |
|---|---|
| **Diario** | Racha de captura (1 hexágono al día basta); recarga de energía; cálculo del mantenimiento; un "pulso" de lore en el Tile del reloj |
| **Semanal** | **Sábado de asedio** (ventana de batalla); misión de clan semanal; ranking local |
| **Mensual** | **Ronda**: los puntos de la ronda vuelven a cero y los hexágonos decaen un 50 % (no del todo, para que no duela tanto como en Turf). **Niveles de clan** al estilo de Munzee. Un día de patrulla abierto a nuevos jugadores |
| **Temporada (unas 10 semanas)** | Capítulo de lore, mecánica nueva, votación de las Corrientes, pase de temporada cosmético; al final, mapa de "frentes" que pasa al canon |
| **Anual** | **La Convergencia:** evento en 1 a 3 ciudades más una versión global en línea; los clanes organizan "convergencias locales" con herramientas oficiales |

### 6.6 Economía y monetización
- **Referencias:** Pokémon GO (más de 1.000 millones en 2025), Monster Hunter Now (270,9 millones acumulados en 2 años) y Pikmin Bloom (más de 100 millones en 4 años, con 2025 como su mejor año). Un juego de nicho bien hecho puede vivir con cifras mucho menores; no conviene planificar pensando en las de Pokémon GO.
- **Propuesta:** solo cosméticos (estilos de bandera, emblemas de clan, efectos AR), un **pase de temporada** y un **tesoro de clan** al que aportan los miembros para desbloquear cosméticos colectivos. **Nada que compre territorio ni combate.**
- **B2B a medio plazo:** Nodos patrocinados por comercios locales (siempre marcados como tales) y eventos con ayuntamientos o de turismo.

### 6.7 Papel de Wear OS (diferenciador)
- **Tile:** estado del hexágono actual (de quién es, cuánta energía queda, una cuenta atrás si hay asedio) y un botón para capturar.
- **Complicación en la esfera:** territorio del clan o racha.
- **Actividad continua:** "patrulla" con vibraciones al cruzar fronteras o al acercarse a una bandera.
- **Captura sin móvil:** confirmar la captura desde el reloj (la ubicación la valida el servidor).
- **Audios de lore** de unos 30 s en el reloj y alertas del clan ("asedio en tu barrio dentro de 2 h").
- **Batería:** usar geovallas y ráfagas de GPS, nunca seguimiento continuo. Desde finales de 2026 los relojes Wear OS pueden usar el GNSS del móvil durante los entrenamientos (Play Services v26.45) para ahorrar batería. La guía de Google pide frecuencias de actualización de los Tiles prudentes y usar la Ongoing Activity API.

### 6.8 Seguridad, legalidad y cumplimiento (desde el primer día)
- **Edad mínima: 14 años en España** (edad de consentimiento de datos según la LOPDGDD), con diseño "como si todos fueran menores". Detalle en [modos-de-juego-chavales.md](modos-de-juego-chavales.md). La política Families de Google Play **prohíbe la ubicación precisa en apps dirigidas solo a niños**.
- **Google Play, 27 de enero de 2027:** cambia la política de permisos de ubicación. El "botón de ubicación" pasa a ser el alcance mínimo recomendado, y para pedir `ACCESS_FINE_LOCATION` hará falta una **declaración en Play Console**. Hay que diseñar la captura para que funcione con el mínimo permiso posible.
- **RGPD (España/UE):** la ubicación es un dato personal. Hay que minimizar (guardar solo eventos de captura, no trayectorias), definir plazos de conservación y no mostrar nunca la posición en vivo de un jugador a otros.
- **Propiedad privada:** exclusión automática de viviendas y un **formulario de baja** con respuesta rápida (las medidas propuestas en el acuerdo de Pokémon GO sirven de referencia: 40 m y 15 días).
- **Seguridad en la calle:** nada de capturas a más de unos 25 km/h (para no jugar conduciendo), avisos al cruzar calles, asedios solo de día en el primer lanzamiento y sin chat anónimo global.

---

## 7. Riesgos principales y cómo mitigarlos [Análisis]

| Riesgo | Probabilidad | Mitigación |
|---|---|---|
| Mapa vacío en el lanzamiento (arranque en frío) | **Alta** | Lanzar **ciudad a ciudad** (empezando por la tuya); bots o NPC de "Malla salvaje" que ocupan hexágonos para que siempre haya algo que capturar; clubes de running y universidades como semilla |
| Un clan monopoliza | Alta | Mantenimiento creciente, rondas con decaimiento, límites de tamaño, bonificación por atacar al líder |
| Trampas de GPS | Alta | Validación en el servidor, integridad del dispositivo, el reloj como segundo factor de presencia (pasos y ritmo cardiaco coherentes con el movimiento), sanciones escalonadas |
| Incidentes físicos | Media | Combate asíncrono, sin posiciones en vivo, exclusiones, ventanas diurnas |
| Batería y rendimiento | Media | Geovallas, ráfagas de GPS, modo reloj usando el GNSS del móvil |
| Coste del lore y los eventos | Media | Capítulos cortos, contenido generado por la comunidad y eventos locales autoorganizados |
| Políticas de las tiendas | Media | Mínimo permiso de ubicación y declaración preparada antes de enero de 2027 |

---

## 8. MVP y hoja de ruta [Análisis]

1. **MVP (3–4 meses, una sola ciudad):** Android y Wear OS (Tile, captura y vibración); hexágonos; Cuadrillas y Clanes; banderas en unos 50 Nodos curados a mano; ronda mensual; ranking local. Sin AR, sin combates y sin alianzas. **Objetivo:** validar que el bucle "salir → capturar → ver el mapa cambiar → avisar al clan" retiene (medir retención a 7 y 30 días y capturas por jugador activo al día).
2. **V1:** asedios asíncronos con ventana semanal, Casas, tesoro de clan y cosméticos.
3. **V2:** primera temporada de lore con las Corrientes, AR en el móvil (ARCore Geospatial API para anclar banderas donde haya cobertura VPS de Street View, con GPS como alternativa en exteriores) y audios en el reloj.
4. **V3:** Federaciones o alianzas, segunda ciudad y evento local de Convergencia.

**Primeras decisiones técnicas sugeridas:** Kotlin + Compose (Compose for Wear OS en el reloj); un backend con geoespacial (PostGIS o H3) y tiempo real para los asedios; Firebase o equivalente para notificaciones; ARCore Geospatial para la AR.

---

## 9. Fuentes

**Mercado y listados**
- [Wikipedia: List of geolocation-based video games](https://en.wikipedia.org/wiki/List_of_geolocation-based_video_games)
- [Best territory games 2026 (BloodRivals, guía de proveedor)](https://www.bloodrivals.com/best-territory-games/)
- [Games like Pokémon GO 2026 (edgeorbital)](https://www.edgeorbital.io/2026/02/14/best-location-based-games-2026/)
- [GPS Territory Games (Fractara)](https://fractara.com/territory-claiming-games)
- [Wikipedia: Location-based game](https://en.wikipedia.org/wiki/Location-based_game)

**Ingress**
- [Ingress Year 13](https://ingress.com/news/ingress-year-13) · [Apollo Anomaly Sites](https://ingress.com/news/2026-apollo-anomalysites) · [Orion Anomaly Sites](https://ingress.com/news/2026-orion-anomalysites) · [+Gamma Anomaly Sites](https://www.ingress.com/news/2026-plusgamma-anomalysites)
- [Calendario T3 2026](https://ingress.com/news/2026-q3-events) · [Calendario T2 2026](https://www.ingress.com/news/2026-q2-events) · [Mission Days T2 2026](https://ingress.com/news/2026-q2-md) · [+Beta Shard Storm](https://ingress.com/news/2025-plusbeta-shardstorm)
- [Canal comunitario IUENG (Telegram)](https://t.me/s/IUENG) · [Killed by Niantic: Ingress Prime](https://killedbyniantic-com.pages.dev/ingress-prime/)
- [Initial Briefing](https://support.ingress.com/hc/en-us/articles/41140308463131-Initial-Briefing) · [Three Strike Discipline Policy](https://support.ingress.com/hc/en-us/articles/41140396093979-Three-Strike-Discipline-Policy) · [Agent Guidelines](https://support.ingress.com/hc/en-us/articles/41140677724827-Ingress-Agent-Guidelines)
- [Fev Games: lore](https://fevgames.net/category/ingress/lore/) · [Ingress Wiki: Niantic Project](https://ingress.fandom.com/wiki/Niantic_Project) · [TV Tropes: Ingress](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/Ingress) · [Smithsonian](https://www.smithsonianmag.com/smart-news/around-world-two-factions-are-battling-control-alternate-reality-game-180955447) · [ARGN: Anomalies](https://www.argn.com/2014/04/google_ingress_recursion_anomaly_event/) · [Niantic: Ingress Prime](https://nianticlabs.com/blog/ingress-prime/)
- [Niantic: Gameplay policy enforcement update](https://nianticlabs.com/blog/gameplay-policy-enforcement-update/) · [Pocketmonsters: 5M+ sanciones](https://pocketmonsters.net/news/4752) · [NME](https://www.nme.com/news/over-5million-pokemon-go-and-harry-potter-wizards-unite-players-have-been-punished-for-cheating-since-2020-2888273)

**Pokémon GO, Scopely y otros juegos de Niantic**
- [PocketGamer.biz: 10.º aniversario y más de 9.000 M](https://www.pocketgamer.biz/pokemon-go-celebrates-10th-anniversary-with-over-9bn-in-revenue/) · [20 M de jugadores semanales](https://www.pocketgamer.biz/pokmon-go-has-20m-weekly-active-players-nearly-nine-years-after-its-global-launch) · [Monster Hunter Now: 271 M](https://www.pocketgamer.biz/monster-hunter-now-celebrates-second-anniversary-and-271m-in-lifetime-player-spending) · [Pikmin Bloom: 100 M](https://www.pocketgamer.biz/pikmin-bloom-hits-100m-after-four-years-as-2025-becomes-its-best-year-yet)
- [TechCrunch: venta a Scopely por 3.500 M](https://techcrunch.com/2025/03/12/pokemon-go-maker-niantic-is-selling-its-games-division-to-scopely-for-3-5b) · [Scopely: un año después](https://www.scopely.com/en/news/inside-the-deal-scopely-leaders-reflect-on-the-niantic-games-acquisition-one-year-in)
- [Sportskeeda: jugadores rurales](https://sportskeeda.com/pokemon/it-s-clear-base-niantic-favors-pokemon-go-player-points-developers-disregard-rural-areas) · [Sportskeeda: incursiones Shadow Mewtwo](https://www.sportskeeda.com/pokemon/news-pokemon-go-community-disappointed-empty-in-person-shadow-mewtwo-raids) · [Wayfarer: Support all players equal](https://community.wayfarer.scopely.com/t/support-all-players-equal/116207) · [Sportskeeda: gimnasios acaparados](https://sportskeeda.com/pokemon/that-s-experience-pokemon-go-reddit-weighs-players-hogging-gyms-in-game) · [Android Authority](https://www.androidauthority.com/pokemon-go-still-difficult-to-play-3580612)
- [VGC: cierre de la app de Apple Watch](https://www.videogameschronicle.com/news/niantic-discontinues-pokemon-gos-apple-smart-watch-app)
- [Harvard JSEL: demanda por invasión de propiedad](https://journals.law.harvard.edu/jsel/2019/04/pokemon-go-class-action-settles-as-augmented-reality-legal-questions-remain/) · [Bloomberg Law: el juez no aprueba el acuerdo](https://news.bloomberglaw.com/product-liability-and-toxics-law/pokemon-go-trespass-settlement-hits-snag) · [NYU JIPEL](https://jipel.law.nyu.edu/pokemon-gos-virtual-trespass-suit-reaches-settlement-agreement/)
- [Game Developer: cierre de Catan: World Explorers](https://gamedeveloper.com/business/niantic-to-shut-down-i-catan-world-explorers-i-after-hitting-design-roadblock) · [Cierre de Wizards Unite](https://gamedeveloper.com/business/niantic-is-shutting-down-harry-potter-wizards-unite) · [SI: "mediocre"](https://videogames.si.com/news/harry-potter-wizards-unite-shut-down-reason) · [PocketGamer.biz](https://www.pocketgamer.biz/harry-potter-wizards-unite-failed-magic)

**Turf, Munzee y Orna**
- [Wikipedia: Turf](https://en.wikipedia.org/wiki/Turf_(video_game)) · [Turf FAQ](https://wiki.turfgame.com/en/wiki/FAQ) · [Turf: Winner zones](https://wiki.turfgame.com/en/wiki/Winner_zones) · [Turf insider febrero de 2025](https://wiki.turfgame.com/sv/wiki/Turf_insider_Februari_2025) · [Turf en la App Store](https://apps.apple.com/us/app/turf/id651577273)
- [Munzee: Clans](https://munzee.zendesk.com/hc/en-us/articles/211253246-Clans) · [Adiós Clan Wars, hola Gauntlet Games](https://munzeeblog.com/?p=47905) · [Intro a Clan Wars](https://munzeeblog.com/munzee-mistakes-introduction-to-zeeops-and-clan-wars/)
- [Orna en la App Store](https://apps.apple.com/us/app/orna-a-geo-rpg/id1451775309) · [Conqueror's Guild (Game Developer)](https://gamedeveloper.com/press-release/northern-forge-studios-announces-the-launch-of-the-conqueror-s-guild-a-new-real-world-territory-control-feature-for-pvp-play-in-mobile-game-orna-the-gps-rpg-) · [PocketGamer](https://www.pocketgamer.com/orna-a-fantasy-mmo-gps-rpg/conquerors-guild) · [MobileSyrup](https://mobilesyrup.com/2019/11/17/orna-gps-rpg-game-review/) · [MassivelyOP](https://massivelyop.com/2022/01/21/massively-on-the-go-ornas-a-definitive-mmoarg-but-it-keeps-you-at-home/)

**Correr para conquistar y celdas**
- [INTVL vs KYRO (Rundida)](https://rundida.com/guide/kyro-territory-run-guide/) · [Reseña de INTVL](https://fueledbylolz.com/2026/06/09/intvl-running-app-review/) · [SportsSteps: INTVL](https://sportssteps.com/intvl-app-turning-every-run-into-a-game-of-territory-and-triumph/) · [Dexerto: KYRO](https://www.dexerto.com/gaming/new-running-app-turns-your-neighborhood-into-a-real-life-civ-7-game-3389630/) · [RunStrict](https://runstrict.com/) · [Motera: ranking](https://www.motera.app/best-gamified-running-app) · [Territory Run (Google Play)](https://play.google.com/store/apps/details?id=com.territoryrun.gps&hl=en_US)
- [Territory Conquest](https://apps.apple.com/us/app/id6759222814) · [RunWar](https://apps.apple.com/app/id6766222248) · [RunStrict en la App Store](https://apps.apple.com/us/app/-/id6760189457) · [Turf Wars](https://apps.apple.com/app/turf-wars/id332185049)
- [TGNG](https://apps.apple.com/us/app/-/id6504048031) · [TerriGo](https://apps.apple.com/us/app/terrigo/id1529482345?uo=4) · [Takeover Game](https://apps.apple.com/us/app/takeover-game/id1553684337) · [IRL Nations](https://www.producthunt.com/p/irl-nations-conquer-the-map-ios) · [BloodRivals (Kotaku)](https://kotaku.com/games/bloodrivals) · [Parallel Kingdom (Gamezebo)](https://www.gamezebo.com/reviews/parallel-kingdom-review/)

**Alianzas en 4X**
- [Guía de KvK (PocketGamer)](https://www.pocketgamer.com/rise-of-kingdoms/kvk-guide/) · [Guía de alianzas (BlueStacks)](https://www.bluestacks.com:443/blog/game-guides/rise-of-kingdoms/rok-ultimate-alliance-guide-en.html) · [Wiki de RoK: Territory](https://riseofkingdoms.fandom.com/wiki/Territory?oldid=9710)

**Wear OS, AR, políticas y comunidad**
- [Android Developers Blog: Building experiences for Wear OS (agosto de 2025)](https://android-developers.googleblog.com/2025/08/building-experiences-for-wear-os.html) · [Wear OS: diseño de Tiles](https://developer.android.com/training/wearables/design/tiles?authuser=9) · [Galería de salud y fitness](https://developer.android.com/wear/gallery/health-fitness?authuser=3) · [Android Authority: GNSS del móvil en el reloj](https://www.androidauthority.com/wear-os-phone-gps-save-battery-life-google-play-services-update-3735821/) · [Wikipedia: Wear OS](https://en.wikipedia.org/wiki/Wear_OS) · [Komoot para Wear OS](https://www.bike-magazin.de/en/workshop/bike-computer/komoot-on-your-smartwatch-new-app-for-wear-os-android/)
- [Zombies, Run! y Wear OS (soporte)](https://support.zombiesrungame.com/hc/en-us/articles/360011619894-Using-Zombies-Run-on-Wear-OS-by-Google) · [TechRadar: Zombies, Run!](https://techradar.com/opinion/zombies-run-is-a-halloween-mobile-fitness-rpg-worth-re-downloading)
- [ARCore Geospatial API](https://developers.google.com/ar/develop/geospatial) · [Geospatial en Jetpack XR](https://developer.android.com/develop/xr/jetpack-xr-sdk/arcore/geospatial)
- [Google Play: política Families](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en) · [Google Play: políticas](https://developer.android.com/distribute/play-policies) · [Políticas actualizadas](https://support.google.com/googleplay/android-developer/answer/17134731?hl=en)
- [Unity: informe de toxicidad 2023](https://gamedevreports.substack.com/p/unity-toxicity-in-multiplayer-games) · [Blog: A Year of Ingressing](https://www.goodreads.com/author_blog_posts/13606516-a-year-of-ingressing?tab=book)
