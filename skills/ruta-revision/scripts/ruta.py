#!/usr/bin/env python3
"""Ruta única de revisión de un documento académico.

Uso:
    python3 -I ruta.py DOCUMENTO.docx|DOCUMENTO.txt CARPETA_SALIDA

Hace, en orden:
  1. Extrae el texto (.docx sin campos de tabla de contenidos; .txt tal cual).
  2. Chequeo mecánico: repeticiones, espacios dobles, paréntesis sin cerrar,
     referencias a tablas, figuras, anexos y capítulos que no aparecen definidas.
  3. Concordancia de citas con la lista de referencias (usa concordancia.py).
  4. Escribe informe.md y informe.html en CARPETA_SALIDA, con resumen y gráfico de barras.

No modifica el documento de entrada. No corrige nada; solo reporta.
"""
import html
import os
import re
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CONCORDANCIA = os.path.join(HERE, '..', '..', 'concordancia-bibliografia', 'scripts', 'concordancia.py')


def extraer_docx(ruta):
    x = zipfile.ZipFile(ruta).read('word/document.xml').decode('utf8')
    x = re.sub(r'<w:instrText[^>]*>.*?</w:instrText>', '', x, flags=re.S)
    x = re.sub(r'<w:tabs>.*?</w:tabs>', '', x, flags=re.S)
    x = re.sub(r'<w:rPr>.*?</w:rPr>', '', x, flags=re.S)
    x = re.sub(r'<w:pPr>.*?</w:pPr>', '', x, flags=re.S)
    lineas = []
    for p in re.findall(r'<w:p[ >].*?</w:p>', x, flags=re.S):
        t = ''.join(re.findall(r'<w:t(?: [^>]*)?>([^<]*)</w:t>', p))
        lineas.append(html.unescape(t))
    return '\n'.join(lineas)


def cargar_texto(ruta):
    if ruta.lower().endswith('.docx'):
        return extraer_docx(ruta)
    with open(ruta, encoding='utf8') as f:
        return f.read()


def chequeo_mecanico(texto):
    hallazgos = []
    lineas = texto.splitlines()
    for i, l in enumerate(lineas, 1):
        es_indice = '…' in l or re.search(r'\.{4,}', l)
        es_rotulo = re.match(r'^\s*(Tabla|Figura)\s+\d+\.\s', l)
        if re.search(r'\S {2,}\S', l) and not es_indice and not es_rotulo:
            hallazgos.append(('Forma', f'Espacios dobles (línea {i})', l.strip()[:120]))
        m = re.search(r'\b(\w+)\s+\1\b', l, flags=re.I)
        if m and m.group(1).lower() not in ('que', 'ja'):
            hallazgos.append(('Ortografía', f'Palabra repetida "{m.group(1)}" (línea {i})', l.strip()[:120]))
        if l.count('(') != l.count(')'):
            hallazgos.append(('Forma', f'Paréntesis sin equilibrio (línea {i})', l.strip()[:120]))

    # Referencias internas: se mencionan, pero ¿están definidas?
    for etiqueta in ('Tabla', 'Figura', 'Anexo', 'Capítulo', 'Ecuación'):
        mencionadas = set(re.findall(rf'\b{etiqueta}s?\s+(\d+)\b', texto, flags=re.I))
        definidas = set(re.findall(rf'^\s*{etiqueta}\s+(\d+)[\.\s:]', texto, flags=re.I | re.M))
        for n in sorted(mencionadas - definidas, key=lambda x: int(x)):
            hallazgos.append(('Consistencia',
                              f'{etiqueta} {n} se menciona pero no aparece definida como título',
                              'Revisar numeración o incluir el elemento'))
    return hallazgos


def concordancia(ruta_texto):
    res = subprocess.run([sys.executable, '-I', CONCORDANCIA, ruta_texto],
                         capture_output=True, text=True)
    if res.returncode == 2:
        return None, 'No se encontró encabezado "Referencias" o "Bibliografía" en el texto.'
    return res.stdout, None


def resumen_html(conteos, total):
    filas = []
    maximo = max(conteos.values()) if conteos else 1
    for cat, n in conteos.items():
        ancho = int(100 * n / maximo) if maximo else 0
        filas.append(
            f'<tr><td>{html.escape(cat)}</td><td>{n}</td>'
            f'<td><div style="background:#4a7;height:14px;width:{ancho}%"></div></td></tr>')
    return f'''<!doctype html><html lang="es"><meta charset="utf-8">
<title>Informe de revisión</title>
<style>body{{font-family:system-ui,sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem}}
table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #ddd;padding:6px;text-align:left;vertical-align:top}}
pre{{background:#f6f6f6;padding:1rem;white-space:pre-wrap}}</style>
<h1>Informe de revisión</h1>
<p>Hallazgos mecánicos: <strong>{total}</strong></p>
<table><tr><th>Categoría</th><th>Hallazgos</th><th>Gráfico</th></tr>
{''.join(filas)}
</table>
<p>Detalle completo en <code>informe.md</code>.</p>
</html>'''


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(1)
    entrada, salida = sys.argv[1], sys.argv[2]
    os.makedirs(salida, exist_ok=True)

    texto = cargar_texto(entrada)
    ruta_texto = os.path.join(salida, 'texto_extraido.txt')
    with open(ruta_texto, 'w', encoding='utf8') as f:
        f.write(texto)

    mecanicos = chequeo_mecanico(texto)
    conc, err = concordancia(ruta_texto)

    conteos = {}
    for cat, _, _ in mecanicos:
        conteos[cat] = conteos.get(cat, 0) + 1
    total = len(mecanicos)

    md = ['# Informe de revisión', '', f'Documento: `{os.path.basename(entrada)}`', '',
          '## Resumen', '', f'- Hallazgos mecánicos: {total}']
    for cat, n in conteos.items():
        md.append(f'- {cat}: {n}')
    md += ['', '## Chequeo mecánico', '']
    if mecanicos:
        md += ['| Categoría | Hallazgo | Fragmento |', '|---|---|---|']
        for cat, desc, frag in mecanicos:
            md.append(f'| {cat} | {desc} | {frag.replace("|", "/")} |')
    else:
        md.append('Sin hallazgos.')
    md += ['', '## Concordancia de citas y referencias', '']
    if err:
        md.append(err)
    else:
        md.append(conc.replace('# Concordancia de citas y referencias', '').strip())
    md += ['', '## Pasos que siguen', '',
           '1. Revisar primero las citas sin entrada y los años distintos.',
           '2. Verificar las citas de alta importancia con `verificacion-de-fuentes`.',
           '3. Dar formato APA con `formato-apa7`.',
           '4. Revisar cifras del modelo con `chequeo-consistencia-modelo`.',
           '5. Redactar observaciones con `revision-documento-academico`.',
           '',
           '> Este informe solo reporta. No corrige el documento.']

    with open(os.path.join(salida, 'informe.md'), 'w', encoding='utf8') as f:
        f.write('\n'.join(md) + '\n')
    with open(os.path.join(salida, 'informe.html'), 'w', encoding='utf8') as f:
        f.write(resumen_html(conteos, total))

    print(f'Listo: {os.path.join(salida, "informe.md")} y informe.html')
    print(f'Hallazgos mecánicos: {total}; concordancia: {"ok" if conc else err}')


if __name__ == '__main__':
    main()
