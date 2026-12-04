#!/usr/bin/env python3
"""Ruta única de revisión, en el orden de METODOLOGIA.md.

Uso:
    python3 -I ruta.py DOCUMENTO.docx|DOCUMENTO.txt CARPETA_SALIDA

Etapas del informe:
  1. Cifras y cálculos: lista las cifras para recalcular (revisión manual guiada).
  2. Estructura, forma y fondo: secciones esperadas, forma y referencias internas.
  3. Normas APA: casos mecánicos de formato de citas y DOI.
  4. Bibliografía: concordancia entre citas y lista de referencias.

Escribe informe.md, informe.html y texto_extraido.txt. No modifica el documento de entrada.
"""
import html
import os
import re
import subprocess
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CONCORDANCIA = os.path.join(HERE, '..', '..', 'concordancia-bibliografia', 'scripts', 'concordancia.py')

SECCIONES = {
    'Problema o planteamiento': r'planteamiento|problema',
    'Pregunta de investigación': r'pregunta',
    'Hipótesis': r'hip[oó]tesis',
    'Objetivos': r'objetivo',
    'Metodología': r'metodolog[ií]a|enfoque metodol',
    'Resultados': r'resultado',
    'Conclusiones': r'conclusi[oó]n',
    'Referencias o bibliografía': r'referencias|bibliograf[ií]a',
}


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


# ---------- Etapa 1: cifras ----------
def etapa_cifras(texto):
    hallazgos = []
    for i, l in enumerate(texto.splitlines(), 1):
        if re.search(r'\d[\d.,]*\s?%|\bpb\b|puntos básicos', l):
            hallazgos.append(('Cifra para recalcular', f'línea {i}', l.strip()[:160]))
    return hallazgos


# ---------- Etapa 2: estructura, forma y fondo ----------
def etapa_estructura(texto):
    hallazgos = []
    for nombre, patron in SECCIONES.items():
        if not re.search(patron, texto, flags=re.I):
            hallazgos.append(('Estructura', f'Sección esperada no encontrada: {nombre}', ''))
    for i, l in enumerate(texto.splitlines(), 1):
        es_indice = '…' in l or re.search(r'\.{4,}', l)
        es_rotulo = re.match(r'^\s*(Tabla|Figura)\s+\d+\.\s', l)
        if re.search(r'\S {2,}\S', l) and not es_indice and not es_rotulo:
            hallazgos.append(('Forma', f'Espacios dobles (línea {i})', l.strip()[:120]))
        m = re.search(r'\b(\w+)\s+\1\b', l, flags=re.I)
        if m and m.group(1).lower() not in ('que', 'ja'):
            hallazgos.append(('Forma', f'Palabra repetida "{m.group(1)}" (línea {i})', l.strip()[:120]))
        if l.count('(') != l.count(')'):
            hallazgos.append(('Forma', f'Paréntesis sin equilibrio (línea {i})', l.strip()[:120]))
    for etiqueta in ('Tabla', 'Figura', 'Anexo', 'Capítulo', 'Ecuación'):
        mencionadas = set(re.findall(rf'\b{etiqueta}s?\s+(\d+)\b', texto, flags=re.I))
        definidas = set(re.findall(rf'^\s*{etiqueta}\s+(\d+)[\.\s:]', texto, flags=re.I | re.M))
        for n in sorted(mencionadas - definidas, key=lambda x: int(x)):
            hallazgos.append(('Referencia interna', f'{etiqueta} {n} se menciona pero no aparece definida',
                              'Revisar numeración o incluir el elemento'))
    return hallazgos


# ---------- Etapa 3: APA (casos mecánicos) ----------
def etapa_apa(texto):
    hallazgos = []
    for i, l in enumerate(texto.splitlines(), 1):
        if re.search(r'doi:\s*10\.', l, flags=re.I) and 'doi.org' not in l:
            hallazgos.append(('APA', f'DOI sin formato https://doi.org/ (línea {i})', l.strip()[:120]))
        if re.search(r'\([^()]*&[^()]*\d{4}[a-z]?\)', l):
            hallazgos.append(('APA', f'"&" dentro de paréntesis en texto en español (línea {i}); confirmar con la guía', l.strip()[:120]))
        if re.search(r'\bet al\b', l) and re.search(r'\b(y|and)\s+\w+,?\s+\w+\s+et al', l):
            hallazgos.append(('APA', f'Posible uso de "et al." con dos autores (línea {i})', l.strip()[:120]))
    return hallazgos


# ---------- Etapa 4: bibliografía ----------
def etapa_bibliografia(ruta_texto):
    res = subprocess.run([sys.executable, '-I', CONCORDANCIA, ruta_texto],
                         capture_output=True, text=True)
    if res.returncode == 2:
        return None, 'No se encontró encabezado "Referencias" o "Bibliografía".'
    return res.stdout, None


def resumen_html(etapas, total):
    filas = []
    maximo = max([len(v) for v in etapas.values()] + [1])
    for nombre, hallazgos in etapas.items():
        n = len(hallazgos)
        ancho = int(100 * n / maximo) if maximo else 0
        filas.append(f'<tr><td>{html.escape(nombre)}</td><td>{n}</td>'
                     f'<td><div style="background:#4a7;height:14px;width:{ancho}%"></div></td></tr>')
    return f'''<!doctype html><html lang="es"><meta charset="utf-8">
<title>Informe de revisión</title>
<style>body{{font-family:system-ui,sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem}}
table{{border-collapse:collapse;width:100%}}td,th{{border-bottom:1px solid #ddd;padding:6px;text-align:left;vertical-align:top}}</style>
<h1>Informe de revisión</h1>
<p>Total de hallazgos y casos a revisar: <strong>{total}</strong></p>
<table><tr><th>Etapa</th><th>Casos</th><th>Gráfico</th></tr>
{''.join(filas)}
</table>
<p>Detalle, en el orden de la metodología, en <code>informe.md</code>.</p>
</html>'''


def tabla(hallazgos):
    if not hallazgos:
        return ['Sin hallazgos.']
    out = ['| Tipo | Hallazgo | Fragmento |', '|---|---|---|']
    for tipo, desc, frag in hallazgos:
        out.append(f'| {tipo} | {desc} | {frag.replace("|", "/")} |')
    return out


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

    e1 = etapa_cifras(texto)
    e2 = etapa_estructura(texto)
    e3 = etapa_apa(texto)
    conc, err = etapa_bibliografia(ruta_texto)
    etapas = {'1. Cifras y cálculos': e1,
              '2. Estructura, forma y fondo': e2,
              '3. Normas APA': e3}
    total = sum(len(v) for v in etapas.values())

    md = ['# Informe de revisión', '',
          f'Documento: `{os.path.basename(entrada)}`',
          'Orden según `METODOLOGIA.md`: cifras, estructura, forma y fondo, APA, bibliografía.', '',
          '## Resumen', '']
    for nombre, hallazgos in etapas.items():
        md.append(f'- {nombre}: {len(hallazgos)}')
    md.append('- 4. Bibliografía: ver sección 4 (concordancia de citas y referencias)')
    md += ['', '## 1. Cifras y cálculos', '',
           'Recalcular cada cifra de la lista con los valores del documento (ver `chequeo-consistencia-modelo`).', '']
    md += tabla(e1)
    md += ['', '## 2. Estructura, forma y fondo', '']
    md += tabla(e2)
    md += ['', '## 3. Normas APA', '']
    md += tabla(e3)
    md += ['', '## 4. Bibliografía', '']
    if err:
        md.append(err)
    else:
        bloque = conc.replace('# Concordancia de citas y referencias', '').replace('\n## ', '\n### ')
        md.append(bloque.strip())
    md += ['', '## Limitaciones', '',
           '- Las cifras se listan para recalcular; el script no verifica por sí solo las fórmulas del modelo.',
           '- El fondo (si la conclusión se sostiene) requiere lectura humana; ver `revision-documento-academico`.',
           '- La concordancia es heurística por autor y año.',
           '- Los espacios dobles en líneas con ecuaciones pueden deberse a símbolos que la extracción no leyó; revisar en el documento original.',
           '- Este informe solo reporta. No corrige el documento.']

    with open(os.path.join(salida, 'informe.md'), 'w', encoding='utf8') as f:
        f.write('\n'.join(md) + '\n')
    with open(os.path.join(salida, 'informe.html'), 'w', encoding='utf8') as f:
        f.write(resumen_html(etapas, total))
    print(f'Listo: {os.path.join(salida, "informe.md")} y informe.html')


if __name__ == '__main__':
    main()
