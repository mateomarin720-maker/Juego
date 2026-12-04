---
name: ruta-revision
description: Punto de entrada único para revisar un documento académico (.docx o texto): extrae el texto, corre el chequeo mecánico y la concordancia de citas, y entrega un informe en Markdown y HTML con los pasos siguientes. Usar cuando el usuario quiera revisar, analizar o visualizar un borrador sin decidir qué skill usar.
---

# Ruta de revisión

Esta es la ruta por defecto. Une los skills de la carpeta en un orden fijo. Los demás skills se usan después, cuando el informe lo indique.

## Orden

1. **Ejecutar la ruta** (un solo comando):

   ```bash
   python3 -I skills/ruta-revision/scripts/ruta.py DOCUMENTO.docx CARPETA_SALIDA
   ```

   Genera `informe.md` (detalle), `informe.html` (resumen visual con barras por categoría) y `texto_extraido.txt`. No modifica el documento.

2. **Leer el informe** en este orden: resumen, consistencia de referencias internas, citas sin entrada, años distintos, forma.

3. **Ampliar según el caso:**
   - Verificar el sentido de las citas importantes: `verificacion-de-fuentes`.
   - Dar formato APA a la bibliografía: `formato-apa7`.
   - Revisar cifras y ecuaciones de un modelo: `chequeo-consistencia-modelo`.
   - Redactar las observaciones finales con prioridades: `revision-documento-academico`.
   - Si el documento es un PDF, convertirlo antes con `extraccion-texto-pdf` y pasar el texto a la ruta.

4. **Entregar** las observaciones como archivo aparte.

## Qué hace la ruta y qué no

- Hace: extracción limpia, espacios dobles y palabras repetidas, paréntesis sin equilibrio, referencias internas (tablas, figuras, anexos, capítulos y ecuaciones) que se mencionan y no aparecen definidas, y concordancia entre citas y lista de referencias.
- No hace: juicio de contenido, verificación de que una fuente sostenga la afirmación, ni revisión de cifras de modelos. Esas partes quedan en los skills de la sección 3.

## Requisitos

- Python 3 (sin dependencias externas).
- El texto debe tener un encabezado "Referencias" o "Bibliografía" para la concordancia. Si no lo tiene, el informe lo indica y el resto se genera igual.

## Límites

- El chequeo de espacios y palabras repetidas puede marcar casos válidos. Revisar cada fragmento antes de corregir.
- Los autores institucionales y los apellidos compuestos pueden requerir revisión manual en la concordancia.
