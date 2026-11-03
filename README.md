# Preparados en El Puerto

App web en español para que una familia de 5 personas de **El Puerto de Santa María (Cádiz)** esté preparada ante una catástrofe: kit de emergencia de 72 horas, plan familiar, protocolos de actuación, infografías, control de caducidades y simulacros.

- **App publicada:** https://claude.ai/artifact/2ena6mBPjdRXwakJjWkoGP
- **Versión autónoma:** abrid `index.html` en cualquier navegador. Si se sirve por HTTPS (por ejemplo, GitHub Pages), se puede instalar como app y funciona sin conexión.

## Qué incluye

| Sección | Contenido |
|---|---|
| Inicio | Nivel de preparación de la familia, próximos pasos, fecha de la próxima revisión del kit (en cada cambio de hora) y mapa de riesgos locales |
| Kit 72 h | Lista de comprobación de la **reserva en casa** y de la **mochila de evacuación**. Las cantidades se calculan según los miembros de la familia y los días de autonomía (3, 7 o 14) |
| Plan familiar | Miembros y tareas, salud y alergias, puntos de encuentro, contacto fuera de la provincia, zona alta ante maremoto, llaves de gas, agua y luz, prácticas. Se puede descargar en .txt y hacer copia de seguridad en .json |
| Qué hacer si… | Protocolos antes, durante y después de: maremoto, terremoto, inundación/DANA, ola de calor, incendio forestal, apagón, accidente químico o radiológico y temporal |
| Infografías | Agua necesaria, línea de tiempo de un maremoto en la Bahía, la mochila por bolsillos, agáchate-cúbrete-agárrate, confinamiento, avisos de AEMET, comunicación y ES-Alert |
| Despensa | Inventario con fechas de caducidad y avisos de lo que caduca pronto |
| Simulacro | Cronómetro para salir de casa con las mochilas (objetivo: menos de 5 min) y un test de 9 situaciones para hacer con los niños |
| Teléfonos y fuentes | 112 y otros teléfonos útiles, canales de alerta y enlaces a documentos oficiales |

Los datos se guardan en el navegador (`localStorage`). Dentro de claude.ai, además, se sincronizan entre las personas que tengan acceso a la app.

## Resumen de la investigación

**Unión Europea.** La Estrategia de la Unión de la Preparación (Comisión Europea, 26 de marzo de 2025) fija el objetivo de que la población sea autosuficiente durante **al menos 72 horas** en una crisis. Es una recomendación, no una obligación. La Comisión no impone una lista cerrada, pero el contenido común es agua, comida no perecedera, medicamentos, radio, linterna, pilas, efectivo, copias de documentos y lo que necesiten niños, mayores y mascotas.

**España.** Protección Civil (Ministerio del Interior) y las comunidades autónomas recomiendan un kit para 72 horas adaptado a cada familia. El sistema **ES-Alert** (cell broadcast) funciona en toda España desde febrero de 2023 y envía alertas a todos los móviles de la zona afectada, sin app.

**Andalucía y la Bahía de Cádiz.**
- *Maremoto:* el Plan de Emergencia ante el Riesgo de Maremotos en Andalucía (junio de 2023) incluye a El Puerto de Santa María y toma como referencia el maremoto de 1755. En la Bahía de Cádiz estima que la ola llegaría en unos **45-60 minutos**. En el simulacro Respuesta25 (20-11-2025) se envió un ES-Alert a toda la costa y se practicaron rescates en el muelle de El Puerto.
- *Terremoto:* la zona sismotectónica Golfo de Cádiz-Gorringe (IGN) ha producido terremotos de magnitud ≈ 8,5 (1755) y ≈ 7,8 (1969).
- *Inundación:* crecidas del Guadalete (avisos naranja y rojo en Jerez en marzo de 2025 y febrero de 2026), sumadas a la pleamar y a los temporales.
- *Apagón:* el 28 de abril de 2025 se cayeron los pagos con tarjeta, los cajeros y la red móvil, y la radio fue la vía de información. Por eso el kit insiste en el efectivo y la radio a pilas.
- *Riesgo radiológico:* la Base Naval de Rota (a ≈ 10 km) recibe escalas de buques de propulsión nuclear. La app explica el protocolo genérico de confinamiento (entra, cierra, escucha) y advierte de no tomar yodo sin indicación sanitaria.

Agua: 2 L por persona y día para beber y cocinar, más 1 L para higiene, y un 50 % más en verano.

## Fuentes principales

- Comisión Europea · [Estrategia de la Unión de la Preparación](https://commission.europa.eu/topics/preparedness_en)
- Ministerio del Interior · [Guía del ciudadano ante el riesgo de maremotos (PDF)](https://www.interior.gob.es/opencms/pdf/archivos-y-documentacion/documentacion-y-publicaciones/publicaciones-descargables/proteccion-civil/Guia_de_informacion_riesgo_tsunamis_126230890.pdf) · [Señales de maremoto](https://www.interior.gob.es/opencms/es/detalle/articulo/Interior-establece-las-senales-que-informaran-a-la-poblacion-ante-maremotos/) · [ES-Alert](https://www.interior.gob.es/opencms/es/detalle/articulo/El-sistema-de-avisos-a-la-poblacion-ante-emergencias-estara-operativo-desde-manana-en-toda-Espana/)
- [Protección Civil](https://www.proteccioncivil.es)
- Junta de Andalucía · [Qué hacer en emergencias](https://www.juntadeandalucia.es/temas/seguridad/emergencias/que-hacer.html) · [Plan de Maremotos de Andalucía (PDF)](https://www.juntadeandalucia.es/sites/default/files/2023-06/Copia%20de%20plan%20de%20emergencia%20ante%20el%20riesgo%20de%20maremotos%20en%20andaluc%C3%ADa.pdf)
- [AEMET · Avisos](https://www.aemet.es/es/eltiempo/prediccion/avisos)
- [IGN · Zona sismotectónica Golfo de Cádiz-Gorringe (PDF)](https://www.ign.es/web/resources/sismologia/tproximos/sismotectonica/pag_sismotectonicas/descargas/ZONAS_SISMOTECTONICAS_GOLFOCADIZ-GORRINGE.pdf)

> Guía informativa. No sustituye a las instrucciones de las autoridades durante una emergencia. Consultad el Plan de Emergencia Municipal del Ayuntamiento de El Puerto para conocer las rutas y zonas seguras oficiales de vuestro barrio.

## Desarrollo

`src/app.html` es la fuente única. Para regenerar la versión autónoma:

```bash
python3 build.py   # genera index.html
```

Archivos: `index.html` (generado), `manifest.webmanifest`, `sw.js` (uso sin conexión) e `icon.svg`.
