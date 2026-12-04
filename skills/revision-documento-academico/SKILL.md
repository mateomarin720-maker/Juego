---
name: revision-documento-academico
description: Revisar un borrador académico (tesis, anteproyecto, artículo o informe) en niveles, desde una revisión mecánica rápida hasta una revisión completa, con observaciones priorizadas y ancladas al texto. Usar cuando el usuario pida revisar, evaluar, comentar u ofrecer observaciones sobre un documento escrito.
---

# Revisión de documento académico

Inspirado en los flujos de revisión de claesbackman (MIT) y en la regla de alcance de los revisores de amatray (sin licencia publicada; redactado de nuevo). Ver `../NOTICE.md`.

## Niveles

- **Nivel 1, mecánico (rápido).** Ortografía, gramática, consistencia interna y cifras, referencias cruzadas, afirmaciones sin sustento. Usar `chequeo-mecanico-texto`.
- **Nivel 2, completo.** Todo lo anterior, más coherencia entre pregunta, hipótesis, objetivos, metodología y resultados; validez de las conclusiones; verificación de fuentes (`verificacion-de-fuentes`) y de cifras (`chequeo-consistencia-modelo`).

Si el usuario no indica nivel, hacer el nivel 2 y decir qué quedó fuera.

## Reglas de alcance

- Señalar lo que está mal: erratas, cifras que no coinciden, referencias rotas, afirmaciones que superan la evidencia.
- No emitir juicios editoriales (contribución, recomendación de publicación) salvo que el usuario los pida. Si se incluyen, separarlos en una sección aparte.
- No leer ni usar versiones antiguas, cartas de respuesta o notas que no estén en la lista de archivos entregados.

## Reglas de precisión

- Cada observación debe citar el texto exacto, con sección o párrafo.
- No reportar algo que no se pudo leer. Si una tabla o figura no es legible, dejarlo fuera y decirlo en limitaciones.
- Es mejor entregar cinco observaciones seguras que treinta dudosas.

## Procedimiento

1. Extraer el texto completo (`extraccion-texto-docx` o `extraccion-texto-pdf`). No revisar solo las primeras páginas.
2. Identificar tipo y estado del documento. En una propuesta no deben aparecer resultados definitivos presentados como hallazgos.
3. Hacer el chequeo mecánico.
4. Si es nivel 2: revisar coherencia de la pregunta a los resultados, validez de las conclusiones, fuentes y cifras.
5. Clasificar cada observación como alta, media o baja.
6. Redactar cada observación con cuatro partes: qué dice el texto (cita exacta), por qué es un problema, evidencia y una recomendación concreta.
7. Cerrar con limitaciones: qué no se verificó y por qué.

## Formato de salida

1. Resumen general (un párrafo).
2. Observaciones de alta prioridad.
3. Verificación de fuentes (confirmadas, mal ajustadas, no verificadas).
4. Observaciones de forma.
5. Recomendaciones numeradas por prioridad.
6. Limitaciones.

Si el usuario quiere copiar el texto o llevarlo a otro documento, entregarlo como archivo Markdown.

## Errores frecuentes

- Juzgar sin leer el texto completo.
- Críticas sin cita ni evidencia.
- Confundir falta de fuente con fuente incorrecta.
- Llenar la lista con observaciones menores antes que con las de fondo.
- Aplicar el formato de otra disciplina sin confirmarlo.
