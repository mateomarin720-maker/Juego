---
name: ruta-revision
description: Punto de entrada único para revisar un documento académico (.docx o texto) en el orden de METODOLOGIA.md: primero cifras y cálculos, luego estructura, forma y fondo, después normas APA y al final bibliografía. Entrega un informe en Markdown y HTML. Usar cuando el usuario quiera revisar, validar o analizar un borrador.
---

# Ruta de revisión

La ruta sigue la metodología de `METODOLOGIA.md`, en este orden fijo:

1. **Cifras y cálculos.** Recalcular cambios, totales, identidades contables y parámetros. Ver `chequeo-consistencia-modelo`.
2. **Estructura, forma y fondo.** Secciones, forma y referencias internas; luego si las conclusiones sostienen la evidencia. Ver `revision-documento-academico`.
3. **Normas APA.** Formato de citas y DOI. Ver `formato-apa7`.
4. **Bibliografía.** Concordancia entre citas y lista, y sentido de las citas clave. Ver `concordancia-bibliografia` y `verificacion-de-fuentes`.

No avanzar a la etapa siguiente con errores abiertos de la anterior sin anotarlos.

## Ejecutar

```bash
python3 -I skills/ruta-revision/scripts/ruta.py DOCUMENTO.docx CARPETA_SALIDA
```

Genera `informe.md` (en las cuatro etapas), `informe.html` (resumen con barras) y `texto_extraido.txt`. No modifica el documento.

## Después del informe

- Etapa 1: recalcular cada cifra marcada y anotar el resultado.
- Etapa 2: redactar las observaciones de fondo con `revision-documento-academico`.
- Etapa 3 y 4: corregir según `formato-apa7` y la concordancia.
- Entregar las observaciones como archivo aparte.

## Límites

- El script lista las cifras para recalcular; no valida fórmulas por sí solo.
- El fondo (si una conclusión se sostiene) requiere lectura humana.
- La concordancia es heurística por autor y año.
