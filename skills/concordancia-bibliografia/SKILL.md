---
name: concordancia-bibliografia
description: Comprobar que las citas del texto y la lista de referencias coinciden (citas sin entrada, entradas sin cita, años distintos, duplicados) y validar DOI. Usar antes de entregar un documento académico o cuando haya que limpiar una bibliografía.
---

# Concordancia de bibliografía

Basado en el skill `validate-bib` de pedrohcgs/claude-code-my-workflow (licencia MIT), adaptado a documentos de texto plano con citas autor-año. Ver `../NOTICE.md`.

Este skill comprueba existencia y estructura. No decide si la fuente sostiene la afirmación; para eso, usar `verificacion-de-fuentes`.

## Pasos

1. **Preparar el texto.** Exportar el documento a texto plano con el cuerpo primero y la lista de referencias al final, precedida por un encabezado "Referencias" o "Bibliografía". Una entrada por línea. (Con `extraccion-texto-docx` o `extraccion-texto-pdf`.)
2. **Ejecutar el script.**

   ```bash
   python3 -I skills/concordancia-bibliografia/scripts/concordancia.py documento.txt > concordancia.md
   ```

3. **Revisar cada sección del informe:**
   - *Citadas sin entrada*: agregar la entrada o corregir el nombre o el año en el texto.
   - *Año distinto*: decidir si el texto o la lista tiene el error (versión, typo, letra a/b).
   - *En la lista y no citadas*: citarlas donde corresponda o eliminarlas.
   - *Entradas no reconocidas*: revisar el formato a mano.
4. **Buscar duplicados.** Dos entradas con el mismo DOI, el mismo título normalizado o el mismo autor, año y revista son probablemente la misma obra. Conservar una y actualizar las citas.
5. **Validar DOI** (si hay acceso a la red). Consultar el registro de Crossref para cada DOI y comparar primer autor, año y título. Diferencias de autor o título son errores graves; diferencias de año suelen ser versión preprint frente a publicada.
6. **Revisar la consistencia de estilo.** Una misma obra no debe citarse con dos formatos (por ejemplo, "Banco de la República" y "BanRep") sin razón. Ver `formato-apa7`.

## Límites del script

- Trabaja por autor y año. Nombres institucionales, apellidos compuestos y citas con "et al." pueden necesitar revisión manual.
- No detecta errores de contenido, ni citas que existen pero no sostienen la afirmación.
- Un año distinto puede ser legítimo (versión preprint frente a publicada); no corregir automáticamente.

## Reglas

- El informe es una lista de sugerencias. No modificar el documento ni la bibliografía sin confirmación.
- Guardar el informe como archivo aparte.
- No inventar entradas para cubrir citas faltantes. Si no se encuentra la fuente, dejarla marcada como pendiente.
