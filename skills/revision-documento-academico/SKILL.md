---
name: revision-documento-academico
description: Revisar un borrador académico (tesis, anteproyecto, artículo o informe) y producir observaciones y recomendaciones priorizadas. Usar cuando el usuario pida revisar, evaluar, comentar o dar observaciones sobre un documento escrito.
---

# Revisión de documento académico

## Entradas

- El archivo del borrador (`.docx`, `.pdf` o `.md`).
- Opcional: normas de citación, guía de la institución o rúbrica.

## Procedimiento

1. **Extraer el texto completo.** Usar el skill `extraccion-texto-docx` o el lector de PDF disponible. No revisar solo las primeras páginas.
2. **Identificar el tipo de documento y su estado.** Propuesta, avance o versión final. El estado cambia las expectativas: en una propuesta no deben aparecer resultados definitivos.
3. **Revisar en este orden:**
   - Coherencia interna: pregunta, hipótesis, objetivos, metodología y resultados deben apuntar a lo mismo.
   - Validez de las conclusiones frente a la evidencia presentada.
   - Fuentes: aplicar `verificacion-de-fuentes`.
   - Cifras: aplicar `chequeo-consistencia-modelo` si hay modelos o tablas numéricas.
   - Redacción, formato, numeración y referencias internas (capítulos, anexos, tablas, ecuaciones).
4. **Clasificar cada observación** en alta, media o baja prioridad.
5. **Escribir cada observación con cuatro partes:** qué dice el documento, por qué es un problema, evidencia concreta (página, sección, cifra o fuente) y una recomendación accionable.
6. **Cerrar con limitaciones de la revisión:** qué no se pudo verificar y por qué.

## Formato de salida

- Resumen general en un párrafo.
- Observaciones de alta prioridad.
- Verificación de fuentes (confirmadas, mal ajustadas, no verificadas).
- Observaciones de forma.
- Recomendaciones numeradas por prioridad.
- Limitaciones.

Entregar como archivo Markdown si el usuario quiere copiar el texto o llevarlo a otro documento.

## Errores frecuentes

- Juzgar el contenido sin leerlo completo.
- Ofrecer críticas sin evidencia concreta.
- Confundir una falta de fuente con una fuente incorrecta.
- Sobrecargar la lista con observaciones menores antes que con las de fondo.
- Exigir el formato de otra disciplina o institución sin confirmarlo.
