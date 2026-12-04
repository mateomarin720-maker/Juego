# Skills reutilizables

Esta carpeta guarda patrones de trabajo y herramientas reutilizables. No forma parte de la aplicación Pareja Picante: no se importa desde `server.js` ni desde `public/`.

Cada subcarpeta contiene un `SKILL.md` con:

- Cuándo usar el skill (`description` en el frontmatter).
- Pasos del procedimiento.
- Criterios de calidad y errores frecuentes.

## Índice

| Skill | Para qué sirve |
|---|---|
| `revision-documento-academico` | Revisar un borrador académico (tesis, anteproyecto, artículo) y producir observaciones priorizadas. |
| `verificacion-de-fuentes` | Comprobar que cada cita existe, respalda la afirmación que se le atribuye y está en la bibliografía. |
| `chequeo-consistencia-modelo` | Recalcular las cifras de un modelo con los parámetros reportados y detectar incoherencias. |
| `extraccion-texto-docx` | Extraer el texto limpio de un `.docx` sin el ruido de campos de tabla de contenidos. |

## Convenciones

- Los skills describen procedimientos, no contienen datos de un trabajo concreto.
- Los resultados de cada revisión se entregan como archivo aparte, no se guardan aquí.
- Si un skill depende de una herramienta externa, indicarla al inicio del `SKILL.md`.
