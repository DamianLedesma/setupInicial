# Anexo: público adolescente, mecánicas de agar.io, pilla-pilla y escondite, y la acción de captura

*9 de diciembre de 2026. Complementa a [ctf-geografico-benchmark.md](ctf-geografico-benchmark.md). Lo marcado como **[Análisis]** es propuesta de diseño, no un dato con fuente. No es asesoramiento legal: antes de lanzar hace falta revisión de un abogado especializado en protección de datos de menores.*

---

## 1. Conclusión

**Sí, y encaja muy bien con un público que ya juega en la calle**, pero obliga a cambiar una cosa de fondo: **un desconocido nunca debe poder saber dónde está un menor**. Por eso el juego se divide en dos capas:

| Capa | Para quién | Qué se juega | Ubicación entre jugadores |
|---|---|---|---|
| **Mundo abierto** (territorio, persistente) | Cualquiera a partir de la edad mínima | El **Sello** (capturar zonas), las **Reliquias** (escondite de objetos), las mecánicas de "masa" de agar.io | **Nunca** se muestra a nadie la posición en vivo de otra persona. Solo se ve el territorio, con retraso |
| **Partidas privadas** (sesiones de 10–45 min) | Grupos de amigos que se conocen | **Contacto** (pilla-pilla), **Infección**, **Sombra** (escondite de personas) | Solo dentro de la partida, aproximada y borrada al terminar |

Las partidas privadas, además, son **el gancho viral**: no necesitan que haya jugadores en la zona (el arranque en frío deja de ser un problema), y un chaval que instala la app invita a 4 o 5 amigos para jugar a pilla-pilla esa tarde. **[Análisis]** Recomiendo meterlas en la primera versión (MVP).

---

## 2. Qué existe ya (pilla-pilla y escondite con GPS)

- **Manhunt IRL** (iOS y Android): los cazadores ven pings de GPS difuminados y el que huye recibe un aviso cuando un cazador se acerca. Hasta 50 jugadores, modos *Manhunt* clásico e *Infección zombi*, sin anuncios, para mayores de 13. Los datos de la partida se borran a las 24 h. Se lanzó en noviembre de 2026 y tiene unas 1.000 instalaciones en Google Play.
- **Hunting Game: IRL Manhunt:** para mayores de 13. Comparte la ubicación en vivo con los jugadores de la partida. Gratis hasta 4 jugadores y con versión Pro de pago.
- **Huntd:** solo usa la ubicación durante la ronda activa, nunca en segundo plano.
- **Manhunt (themanhuntapp.com):** para mayores de 18 o con permiso de los padres. **"Pilla" por Bluetooth**: el contacto se detecta por proximidad, sin tocarse.
- **Hide Tag:** se puede jugar sin crear cuenta y tiene repeticiones de la partida.
- **Jet Lag: The Game – Hide and Seek** (juego de mesa de Nebula basado en el programa de YouTube): el que se esconde usa el transporte público y luego se queda en una zona; los buscadores **hacen preguntas** sobre su ubicación para acotar el área. Las reglas detalladas que encontré están en webs de fans, no en la del editor.

**Lectura [Análisis]:** hay demanda y modelos de privacidad de referencia (ubicación difuminada, solo durante la ronda, borrado a las 24 h). Pero todas son **herramientas de fiesta sin persistencia**: no hay territorio, progreso de equipo ni lore. Tu diferencia es que **las partidas alimentan el mundo persistente**.

---

## 3. Marco legal y de seguridad para menores (lo que condiciona el diseño)

- **España:** la edad para consentir el tratamiento de datos sigue siendo **14 años** (LOPDGDD). Un anteproyecto de 2025 quería subirla a 16, pero decayó. La propuesta de **EU Kids Act** fijaría 16 (14 en España) y exigiría que geolocalización, rastreo y notificaciones vengan **desactivados por defecto**.
- **Reino Unido (Children's Code, menores de 18):** la geolocalización debe estar **desactivada por defecto** salvo que sea esencial para el servicio, y cualquier opción que muestre la ubicación del menor a otros **vuelve a "off" al terminar cada sesión**.
- **Google Play (política Families):** una app dirigida **solo a niños** no puede pedir ubicación precisa. Si el público es mixto, se aplican restricciones a los identificadores de menores o de usuarios de edad desconocida.

**Decisiones recomendadas [Análisis]:**
1. **Edad mínima de 14 años** en España al lanzar, con verificación de edad razonable y **sin modo para menores de 14**.
2. **Diseño "como si todos fueran menores"** para todo el mundo: ubicación compartida solo dentro de una partida, difuminada y desactivada al terminar; nada de chat abierto con desconocidos.
3. **Ventanas de juego configurables** para menores: por defecto sin partidas durante el horario escolar ni de noche (por ejemplo, de 21:00 a 8:00).
4. **Exclusiones:** carreteras y vías de tren, agua, interiores de colegios, hospitales y viviendas.
5. **Seguridad en movimiento:**
   - Nada de interacción con la pantalla por encima de unos 6 km/h; el **reloj vibra** y se mira la calle.
   - Por encima de unos 20 km/h (patinete eléctrico) no se suma nada.
   - Las bicis y los patinetes cuentan para *trazar*, pero no para las partidas de contacto.
6. **Contra el acoso:** el pilla-pilla y el escondite de personas solo existen entre jugadores que **se han añadido en persona** (escaneando un QR o acercando los móviles), nunca entre desconocidos. Hay botones para salir de la partida, bloquear y denunciar.

---

## 4. La acción central: el **Sello** (semicompleja e integrada en el lore)

**Lore:** la Malla no se conquista solo con estar en un sitio, hay que **coserla**. Quien quiere reclamar un trozo de ciudad lo rodea con su **Hilo**, lo **afina** con la frecuencia de su Corriente y lo **ancla** con la presencia de su gente. Un Sello mal hecho se deshace solo.

Dura **entre 3 y 10 minutos** en tres fases:

### Fase 1: Trazar (paper.io / agar.io)
- Recorres a pie, en bici o en patinete un **bucle cerrado** alrededor de los hexágonos que quieres reclamar. El área encerrada es tu reclamación: cuanto más grande, más puntos, pero más tiempo expuesto.
- **Corte de Hilo:** si un rival cierra **su propio bucle cruzando tu Hilo** mientras trazas, lo corta. **[Análisis]** Esto se calcula en el servidor y **nadie ve la posición de nadie**: solo recibes "tu Hilo ha sido cortado en el sector norte". La gracia de paper.io sin exponer a nadie.
- **En el reloj:** una vibración por cada lado cerrado y un aviso cuando el bucle está a punto de cerrarse.

### Fase 2: Afinar (minijuego AR o en el reloj, 20–60 s)
- En el **Nodo** central (o en el centro del área), un minijuego de patrón o ritmo con la **frecuencia de tu Corriente**:
  - **Raíz:** mantener la presión estable.
  - **Chispa:** encadenar toques rápidos.
  - **Eco:** repetir una secuencia, como el Simón.
- En el **móvil** se ve en AR (la Malla vibra sobre la plaza real). En el **reloj** se juega con vibraciones y toques, sin mirar la pantalla.
- La dificultad sube si el área está **disputada** (otro equipo la tiene o la está sellando).

### Fase 3: Anclar (2–5 min quieto dentro del área)
- La Malla "responde a los cuerpos": **cada compañero presente acorta el anclaje**. La presencia se comprueba con **Bluetooth entre los dispositivos de tu equipo** (co-presencia), no compartiendo la ubicación de nadie.
- Si un rival hace su propio Afinar en la misma zona, empieza un **Pulso** (un duelo de minijuegos simultáneos) y gana el que tenga más "Carga" (ver la sección 5) y mejor ejecución.

**Puntos del Sello** = área × calidad del afinado × multiplicador por compañeros presentes × multiplicador si la zona estaba disputada.

**Por qué funciona para chavales [Análisis]:** se mueven (trazar), se lucen (afinar), lo hacen **en grupo** (anclar) y hay tensión aunque no haya rivales a la vista (¿me cortarán el Hilo?). Hay que **ir juntos al mismo sitio**, que es justo lo que ya hacen.

---

## 5. Mecánicas de agar.io traducidas al mundo real (mundo abierto)

| agar.io | En el juego | Efecto de diseño [Análisis] |
|---|---|---|
| **Masa** | **Carga**: crece con cada Sello y Reliquia; personal y de grupo | Mide el progreso de forma visible y da de qué presumir |
| **Lo grande es lento** | Con mucha Carga, los Sellos tardan más en anclar y la Carga **se disipa** poco a poco | Anti-bola de nieve: los grupos pequeños y activos son más ágiles |
| **Comerse a otro un 25 % más pequeño** | En un **Pulso**, si tu equipo presente tiene ≥1,25× la Carga del rival, **absorbes** su Sello en curso | Recompensa juntarse; el que va solo aprende a evitar zonas calientes |
| **Dividirse (split)** | **Desdoblar**: el grupo se parte para sellar dos áreas a la vez, cada mitad con la Carga partida | Decisión táctica: abarcar más a cambio de exponerse |
| **Virus** | **Nudos**: zonas de Malla dañada que **revientan** las Cargas grandes que los cruzan y dan premio a las pequeñas | Freno natural a los dominadores y algo que esquivar al trazar |
| **Expulsar masa (W)** | **Ceder Carga** a un compañero | Los veteranos "empujan" a los nuevos y reclutar compensa |
| **Ranking en vivo** | Top de la zona con **retraso de 15 min** y solo con nombres de equipo | Rivalidad sin exponer dónde está nadie |

---

## 6. Pilla-pilla y escondite

### 6.1 **Contacto** (pilla-pilla, partida privada)
- **Lore:** la *Estática* salta de cuerpo en cuerpo; quien la lleva la pasa con un toque.
- **Detección del "pillado":** Bluetooth o UWB entre los dispositivos. El UWB de los móviles suele bastar para saber si alguien está a 1 m (desviación típica por debajo de 25 cm, con fallos ocasionales de varios metros). El Bluetooth normal solo afina a unos metros. **[Análisis]** Para evitar discusiones, el que pilla **pulsa o toca la pantalla y el sistema confirma que están a ≤2 m**. Sin UWB, se usa Bluetooth con confirmación.
- **Modos:**
  - **Contacto clásico:** pasa la Estática.
  - **Infección:** cada pillado se une a los cazadores; el último que queda gana.
  - **Banderas:** CTF físico con una bandera virtual en cada base.
- **Conexión con el mundo:** si la partida se juega **dentro de un hexágono**, el equipo ganador obtiene un bonus de anclaje en ese hexágono durante 24 h. Así el pilla-pilla de la tarde **mueve el mapa**.

### 6.2 **Sombra** (escondite de personas, partida privada, estilo Manhunt / Jet Lag)
- **Lore:** el *Portador* lleva un fragmento que la Malla intenta ocultar y los *Rastreadores* siguen sus ecos.
- **Mecánica:**
  - Zona de juego delimitada por quien crea la partida.
  - El escondido aparece como un **hexágono grande y difuminado cada 3–5 minutos**.
  - Los buscadores pueden **gastar Carga en preguntas** ("¿estás a menos de 300 m de una fuente?", "¿al norte de la plaza?"), al estilo de Jet Lag.
  - El escondido responde automáticamente y gana **contra-cartas** ("ruido": un ping falso).
  - La partida termina con un "pillado" por proximidad o al acabarse el tiempo.
- **Reloj:** el escondido nota una vibración de "frío/caliente" cuando un rastreador se acerca, como el aviso de Manhunt IRL.

### 6.3 **Reliquias** (escondite de objetos, mundo abierto y seguro)
- **Lore:** los clanes esconden reliquias de su Corriente en su territorio para protegerlo.
- Un clan **esconde un objeto AR** en un punto de su zona (no en exclusiones) y los rivales lo buscan con **frío/caliente en el reloj** y pistas de lore.
- Encontrar una reliquia **debilita las defensas** del territorio rival y da Carga.
- **Se esconden objetos, no personas.** Es la versión del escondite que puede jugarse entre desconocidos.

---

## 7. Lo que atrae a este público (ajustes de producto) [Análisis]

- **Sesiones cortas** (5–15 min) entre otras cosas: un Sello o una partida rápida.
- **Identidad de crew:**
  - **Firmas** del clan visibles en AR sobre el territorio, como un grafiti digital. Hechas con un editor de pegatinas y plantillas, **sin texto libre ni imágenes subidas**, para evitar abusos.
  - Colores, gritos de guerra predefinidos y repeticiones para compartir en redes sin mostrar ubicaciones exactas.
- **El reloj, opcional:** pocos adolescentes llevan un reloj Wear OS. Todo debe poder jugarse con el móvil, y el reloj es un **plus** (manos libres, vibraciones, seguridad al moverse), no un requisito.
- **Móviles modestos:** la AR también debe ser opcional; el Afinar tiene una versión 2D para los dispositivos sin ARCore.
- **Monetización:** solo cosméticos (firmas, efectos, ropa del avatar) y un pase de temporada **sin cajas de botín**. **Límites de gasto para menores** y nada que dé ventaja en el Sello o en los Pulsos.

---

## 8. Cambios al plan de la primera versión [Análisis]

**MVP revisado (una ciudad):**
1. **Partidas privadas: Contacto e Infección** (crecimiento viral por invitación; no necesitan densidad de jugadores).
2. **Sello** completo (Trazar, Afinar 2D o en el reloj, Anclar con co-presencia) sobre la rejilla hexagonal.
3. **Carga** con disipación (la mecánica central de agar.io) y ranking local con retraso.
4. Edad mínima de 14 años, ubicación solo dentro de la partida, ventanas horarias y exclusiones.

**V1:** Sombra (escondite de personas), Reliquias, Pulsos y Nudos, y AR en el Afinar.
**V2:** Casas y Federaciones, temporadas de lore con las Corrientes y asedios.

**Qué medir en el piloto:**
- Invitaciones por jugador nuevo y porcentaje de invitados que juegan una partida.
- Sellos por grupo y semana.
- Retención a 7 y 30 días.
- **Incidencias de seguridad y denuncias** (objetivo: cero incidentes graves; revisar cada denuncia).

---

## Fuentes

- [Manhunt IRL (App Store)](https://apps.apple.com/us/app/manhunt-irl-real-life-gps-tag/id6817872685) · [Manhunt IRL (Google Play)](https://play.google.com/store/apps/details?id=game.manhunt.app) · [Hunting Game (Google Play)](https://play.google.com/store/apps/details?id=com.jasperaelvoet.HuntingGame&hl=en_US) · [Huntd (Google Play)](https://play.google.com/store/apps/details?id=nl.huntd.app&hl=en_US) · [Manhunt (themanhuntapp.com)](https://themanhuntapp.com/) · [Hide Tag](https://hidetag.app/) · [Hide Tag (Google Play)](https://play.google.com/store/apps/details?id=gg.hidetag.app&hl=en_US)
- [Jet Lag: Hide and Seek (Nebula)](https://store.nebula.tv/products/hideandseek) · [Reglas (web de fans): inicio rápido](https://jetlag-hide-and-seek.pages.dev/docs/quick_start_guide) · [Zonas de escondite](https://jetlag-hide-and-seek.pages.dev/docs/hiding/hiding_zones)
- [ICO Children's Code: geolocalización](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/10-geolocation/) · [ICO: ajustes por defecto](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/age-appropriate-design-a-code-of-practice-for-online-services/7-default-settings/) · [ICO: progreso, agosto de 2024](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/childrens-code-guidance-and-resources/children-s-code-strategy-progress-update/)
- [Osborne Clarke: EU Kids Act y reformas en España](https://www.osborneclarke.com/insights/eu-kids-acts-proposed-new-online-child-protection-rules-signal-legal-reforms-spain)
- [Google Play: política Families](https://support.google.com/googleplay/android-developer/answer/9893335?hl=en)
- [Evaluación del UWB en móviles (arXiv 2303.11220)](https://ar5iv.labs.arxiv.org/html/2303.11220) · [Android: calibración de presencia](https://source.android.com/docs/core/connect/presence-requirements?authuser=8) · [NXP: UWB y BLE](https://www.nxp.com/company/about-nxp/smarter-world-blog/BL-UWB-AND-BLUETOOTH-LOW-ENERGY)
