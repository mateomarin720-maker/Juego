---
name: extraccion-texto-pdf
description: Convertir un PDF a texto o markdown por partes, usando pdftotext cuando está disponible. Usar cuando haya que leer, resumir o revisar un PDF largo.
---

# Extracción de texto de PDF

Basado en el flujo de claesbackman (MIT), reescrito. Ver `../NOTICE.md`.

## Procedimiento

1. **Comprobar si `pdftotext` está disponible** (`which pdftotext`). Si está, usarlo: es mucho más rápido que leer página por página y consume menos contexto.
2. **Obtener el número de páginas** con `pdfinfo` si está disponible.
3. **Extraer el texto completo** con `pdftotext -layout`. El carácter de salto de página (`\f`) separa las páginas y sirve para numerarlas.
4. **Recortar la bibliografía y los anexos** si el usuario no los necesita, usando el marcador de sección.
5. **Guardar la salida** en un archivo de texto fuera de la carpeta del PDF original.
6. **Leer por rangos de líneas** si el archivo es grande.

Si `pdftotext` no está disponible, leer el PDF por páginas con la herramienta de lectura de PDF. Para documentos de más de 40 páginas, avisar que puede tardar más y trabajar en la conversación principal, no en un subagente.

## Ejemplo de comando

```bash
pdftotext -layout "$PDF" salida.txt
awk 'BEGIN{p=1} /\f/{p++} {print "[p." p "] " $0}' salida.txt > salida_paginada.txt
```

## Limitaciones

- Las tablas complejas pueden perder su estructura en modo texto; revisar las cifras contra la imagen de la página.
- Las ecuaciones aparecen como texto aproximado. Para verificarlas, leer la página como imagen.
- PDF escaneados no tienen capa de texto; en ese caso usar OCR si está disponible.
