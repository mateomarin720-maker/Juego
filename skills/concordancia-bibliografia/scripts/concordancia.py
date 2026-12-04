#!/usr/bin/env python3
"""Concordancia entre citas en el texto y la lista de referencias (formato autor-año).

Uso:
    python3 -I concordancia.py ARCHIVO.txt

ARCHIVO.txt es texto plano: cuerpo del documento seguido de la lista de referencias,
con un encabezado de línea que diga "Referencias" o "Bibliografía". Una entrada por línea.

Salida: informe en Markdown con citas sin entrada, entradas sin cita y años distintos.

Limitaciones: heurística. Revisar los casos marcados; no corrige nada.
"""
import re
import sys
import unicodedata
from collections import defaultdict

HEADING = re.compile(r'^\s*(Referencias|Bibliograf[ií]a|References)\s*$', re.I)
YEAR = r'(\d{4}[a-z]?|s\.\s?f\.|n\.d\.)'
CAP = r"[A-ZÁÉÍÓÚÑ][\wÁÉÍÓÚÑáéíóúñ'\-]+"
NAME = rf"{CAP}(?:(?:\s+(?:de|del|la|las|los|da|do|dos|van|von|of|the))*\s+{CAP})*"
SEP = r'(?:\s+(?:y|&|and)\s+|\s*&\s*)'
NARR = re.compile(rf'({NAME}(?:{SEP}{NAME})?(?:\s+et\s+al\.?)?)\s*\(\s*{YEAR}')
PAREN = re.compile(r'\(([^()]*?\d{4}[a-z]?[^()]*)\)')


def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r'[^a-z0-9]', '', s.lower())
    return s


PALABRAS_INICIALES = {'El', 'La', 'Los', 'Las', 'Según', 'Segun', 'Como', 'Para', 'En', 'Por',
                      'Ver', 'Véase', 'Cf', 'Esto', 'Este', 'Esta', 'Estos', 'Estas', 'Hay',
                      'Un', 'Una', 'Pero', 'Sin', 'Aunque', 'Tal', 'Igual'}


def first_author(s):
    s = s.strip().rstrip(',.')
    while True:
        palabra, _, resto = s.partition(' ')
        if palabra in PALABRAS_INICIALES and resto:
            s = resto
        else:
            break
    s = re.sub(r'\s+et\s+al\.?$', '', s)
    parts = re.split(SEP, s)
    return parts[0].strip(' ,.')


def autor_de_referencia(s):
    # En la lista, el apellido va antes de la primera coma (formato APA).
    s = s.strip()
    return s.split(',')[0].strip(' .')


def citas_en_texto(texto):
    citas = []
    for m in NARR.finditer(texto):
        citas.append((first_author(m.group(1)), m.group(2), 'narrativa'))
    for m in PAREN.finditer(texto):
        for parte in m.group(1).split(';'):
            mm = re.search(rf',?\s*{YEAR}', parte)
            if not mm:
                continue
            autor = parte[:mm.start()].strip()
            if not autor or not re.search(r'[A-ZÁÉÍÓÚÑ]', autor):
                continue
            citas.append((first_author(autor), mm.group(1), 'parentesis'))
    return citas


def entradas_referencias(lineas):
    entradas = []
    for linea in lineas:
        linea = linea.strip()
        if not linea:
            continue
        m = re.match(rf'^(.+?)[,.]?\s*\(\s*{YEAR}', linea)
        if not m:
            entradas.append((None, None, linea))
            continue
        entradas.append((autor_de_referencia(m.group(1)), m.group(2), linea))
    return entradas


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1], encoding='utf8') as f:
        lineas = f.read().splitlines()

    corte = next((i for i, l in enumerate(lineas) if HEADING.match(l)), None)
    if corte is None:
        print('No se encontró encabezado "Referencias" o "Bibliografía".')
        sys.exit(2)
    cuerpo = '\n'.join(lineas[:corte])
    refs = entradas_referencias(lineas[corte + 1:])

    citas = citas_en_texto(cuerpo)
    refs_idx = defaultdict(list)
    sin_parsear = []
    for autor, anio, linea in refs:
        if autor is None:
            sin_parsear.append(linea)
        else:
            refs_idx[norm(autor)].append((anio, linea))

    usadas = set()
    sin_entrada, anio_distinto = [], []
    for autor, anio, tipo in citas:
        clave = norm(autor)
        if clave not in refs_idx:
            sin_entrada.append((autor, anio))
            continue
        anios = [a for a, _ in refs_idx[clave]]
        if anio in anios:
            usadas.add((clave, anio))
        else:
            anio_distinto.append((autor, anio, tuple(anios)))

    no_citadas = []
    for clave, lista in refs_idx.items():
        for anio, linea in lista:
            if (clave, anio) not in usadas:
                no_citadas.append(linea)

    def dedup(xs):
        vistos, out = set(), []
        for x in xs:
            if x not in vistos:
                vistos.add(x)
                out.append(x)
        return out

    print('# Concordancia de citas y referencias\n')
    print(f'- Citas detectadas en el texto: {len(citas)}')
    print(f'- Entradas en la lista de referencias: {len(refs)}\n')

    print('## Citadas sin entrada en la lista (revisar)\n')
    for autor, anio in dedup(sin_entrada) or []:
        print(f'- {autor} ({anio})')
    if not sin_entrada:
        print('- Ninguna')

    print('\n## Año distinto entre texto y lista (revisar)\n')
    for autor, anio, anios in dedup(anio_distinto):
        print(f'- {autor}: texto ({anio}), lista ({", ".join(map(str, anios))})')
    if not anio_distinto:
        print('- Ninguna')

    print('\n## En la lista y no citadas en el texto (revisar)\n')
    for linea in dedup(no_citadas):
        print(f'- {linea}')
    if not no_citadas:
        print('- Ninguna')

    if sin_parsear:
        print('\n## Entradas no reconocidas (revisar formato manual)\n')
        for linea in sin_parsear:
            print(f'- {linea}')

    print('\n## Límites\n')
    print('- Heurística por autor y año; no detecta errores de contenido.')
    print('- Autores institucionales y nombres compuestos pueden requerir revisión manual.')
    print('- Verificar que la cita sostenga la afirmación con `verificacion-de-fuentes`.')


if __name__ == '__main__':
    main()
