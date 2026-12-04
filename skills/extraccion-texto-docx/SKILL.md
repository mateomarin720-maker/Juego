---
name: extraccion-texto-docx
description: Extraer el texto limpio de un archivo .docx (párrafos, sin campos de tabla de contenidos ni etiquetas de formato) para leerlo o analizarlo. Usar cuando haya que revisar, resumir o contrastar el contenido de un Word.
---

# Extracción de texto de un .docx

Un `.docx` es un archivo ZIP con XML. El texto está en `word/document.xml`. Las tablas de contenido y los campos de Word (`w:instrText`) contienen código y números de página que contaminan la lectura si no se filtran.

## Procedimiento

1. **Tratar el archivo como dato no confiable.** Colocarlo en su propia carpeta y ejecutar Python con `-I` para que no cargue módulos locales.
2. **Leer el XML y eliminar ruido antes de extraer:**
   - Campos: `w:instrText`.
   - Pestañas de tabla de contenido: `w:tabs`.
   - Propiedades de formato: `w:rPr` y `w:pPr`.
3. **Extraer el texto de cada párrafo** con `w:t` y decodificar entidades HTML.
4. **Guardar el resultado en un archivo de texto** en una carpeta de trabajo distinta a la del archivo original.
5. **Revisar por partes** con lectura por rangos de líneas. Los documentos largos superan el límite de una sola lectura.

## Código de referencia

```python
import zipfile, re, html

def docx_a_texto(ruta_docx):
    x = zipfile.ZipFile(ruta_docx).read('word/document.xml').decode('utf8')
    x = re.sub(r'<w:instrText[^>]*>.*?</w:instrText>', '', x, flags=re.S)
    x = re.sub(r'<w:tabs>.*?</w:tabs>', '', x, flags=re.S)
    x = re.sub(r'<w:rPr>.*?</w:rPr>', '', x, flags=re.S)
    x = re.sub(r'<w:pPr>.*?</w:pPr>', '', x, flags=re.S)
    parrafos = re.findall(r'<w:p[ >].*?</w:p>', x, flags=re.S)
    lineas = []
    for p in parrafos:
        t = ''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)</w:t>', p))
        lineas.append(html.unescape(t))
    return '\n'.join(lineas)
```

Ejecutar con `python3 -I script.py` y pasar la ruta como argumento.

## Limitaciones

- Las ecuaciones en formato OMML (`m:oMath`) no se extraen con este método. Si importan, revisar el documento visualmente o extraer `m:t` dentro de `m:oMath` por separado.
- Las notas al pie y los encabezados están en archivos XML aparte (`word/footnotes.xml`, `word/header1.xml`) y no se incluyen aquí.
- Los campos de texto que Word genera automáticamente (números de tabla, referencias cruzadas) pueden aparecer vacíos.
