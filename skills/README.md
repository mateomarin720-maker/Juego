# Skills reutilizables

**Punto de entrada:** para revisar un documento, empieza por `ruta-revision/`. Ejecuta `ruta-revision/scripts/ruta.py`. La metodología de validación está en `ruta-revision/METODOLOGIA.md`. Los demás skills se usan después.

Patrones y herramientas de trabajo reutilizables. No forman parte de ninguna aplicación: no se importan desde código ni se despliegan.

Cada subcarpeta tiene un `SKILL.md` con el frontmatter `name` y `description`, y el procedimiento. Las fuentes y licencias de las ideas tomadas están en `NOTICE.md`.

## Índice

| Skill | Para qué sirve |
|---|---|
| `revision-documento-academico` | Revisar un borrador en dos niveles (mecánico y completo), con observaciones priorizadas y ancladas al texto. |
| `chequeo-mecanico-texto` | Revisión rápida de ortografía, consistencia de cifras, referencias cruzadas y afirmaciones sin sustento. |
| `verificacion-de-fuentes` | Verificar cada cita a nivel de afirmación, con veredictos y revisión de bibliografía. |
| `chequeo-consistencia-modelo` | Verificar un modelo en etapas: parámetros, relaciones, identidades, signos, sensibilidad. |
| `extraccion-texto-docx` | Extraer texto limpio de un `.docx`. |
| `extraccion-texto-pdf` | Extraer texto de un PDF por partes, con pdftotext cuando está disponible. |
| `ruta-revision` | **Ruta única**: extrae, chequea y entrega un informe en Markdown y HTML. Empieza aquí. |
| `grafo-conocimiento` | Grafo de conocimiento con Graphify para corpus grandes y preguntas entre documentos. No para un solo documento. |
| `lit-review-economia` | Estructurar una revisión de literatura: búsqueda, resúmenes, síntesis y vacíos. |
| `formato-apa7` | Revisar y corregir citas y referencias en APA 7 (texto, lista, DOI, casos especiales). |
| `concordancia-bibliografia` | Comparar citas del texto con la lista de referencias (faltantes, huérfanas, años distintos) con un script. |

## Convenciones

- Los skills describen procedimientos; no contienen datos de ningún trabajo concreto.
- Los resultados de cada revisión se entregan como archivo aparte; no se guardan aquí.
- Si un skill depende de una herramienta externa, indicarla al inicio del `SKILL.md`.
- Al reutilizar texto de una fuente con licencia, conservar el aviso en `NOTICE.md`.
