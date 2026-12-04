#!/usr/bin/env python3
"""Valida si las fórmulas declaradas reproducen las cifras reportadas.

Uso:
    python3 -I validar_formulas.py especificacion.json > informe.md

Especificación (JSON):
{
  "constantes": {"R": 0.20, "b": 0.001, "c": 0.02, "N": 4},
  "escenarios": {
     "base":  {"W": 100, "alpha": 0.0},
     "a10":   {"W": 100, "alpha": 0.1}
  },
  "calculos": [
     {"id": "K",       "expr": "W*(1-alpha)",            "reportado": {"base": 94.1176}, "tol": 0.001},
     {"id": "rA",      "expr": "R - b*K",                "reportado": {"base": 0.10588}, "tol": 0.001},
     {"id": "utilidad","expr": "(rA - rD - c)*K/N",      "reportado": {"base": 2.1622},  "tol": 0.001}
  ],
  "identidades": [
     {"id": "balance", "expr": "K + alpha*W - W", "cero": true, "tol": 0.01}
  ]
}

Reglas:
- Cada cálculo se evalúa por escenario en orden; un cálculo puede usar resultados previos.
- Un valor reportado se compara con tolerancia relativa `tol` (por defecto 0.001).
- Una identidad debe valer cero (`cero: true`) con tolerancia absoluta `tol`.
- Si falta una variable, se marca como "no evaluable" y se indica cuál falta.
- Solo operadores aritméticos y funciones abs, min, max, sqrt. No se ejecuta código arbitrario.
"""
import ast
import json
import math
import operator
import sys

OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
       ast.Div: operator.truediv, ast.Pow: operator.pow, ast.USub: operator.neg,
       ast.UAdd: operator.pos}
FUNCS = {'abs': abs, 'min': min, 'max': max, 'sqrt': math.sqrt}


class Faltante(Exception):
    pass


def evaluar(expr, variables):
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return n.value
        if isinstance(n, ast.Name):
            if n.id in variables:
                return variables[n.id]
            raise Faltante(n.id)
        if isinstance(n, ast.BinOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.left), ev(n.right))
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPS:
            return OPS[type(n.op)](ev(n.operand))
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in FUNCS:
            return FUNCS[n.func.id](*[ev(a) for a in n.args])
        raise ValueError(f'Expresión no permitida: {ast.dump(n)[:60]}')
    return ev(ast.parse(expr, mode='eval'))


def fmt(x):
    return f'{x:.6g}' if isinstance(x, float) else str(x)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1], encoding='utf8') as f:
        spec = json.load(f)
    const = spec.get('constantes', {})
    filas, resumen = [], {'OK': 0, 'DIFERENTE': 0, 'NO_EVALUABLE': 0}

    for esc, vars_esc in spec['escenarios'].items():
        base = {**const, **vars_esc}
        for calc in spec['calculos']:
            cid = calc['id']
            try:
                valor = evaluar(calc['expr'], base)
                base[cid] = valor
            except Faltante as e:
                resumen['NO_EVALUABLE'] += 1
                filas.append((cid, esc, f'falta {e.args[0]}', '', '', 'NO_EVALUABLE'))
                continue
            rep = calc.get('reportado', {}).get(esc)
            if rep is None:
                filas.append((cid, esc, fmt(valor), '-', '-', 'sin referencia'))
                continue
            tol = calc.get('tol', 0.001)
            dif = (valor - rep) / rep if rep else valor - rep
            estado = 'OK' if abs(dif) <= tol else 'DIFERENTE'
            resumen[estado] += 1
            filas.append((cid, esc, fmt(valor), fmt(rep), f'{dif:+.4%}', estado))

        for ident in spec.get('identidades', []):
            try:
                valor = evaluar(ident['expr'], base)
            except Faltante as e:
                resumen['NO_EVALUABLE'] += 1
                filas.append((ident['id'], esc, f'falta {e.args[0]}', '', '', 'NO_EVALUABLE'))
                continue
            tol = ident.get('tol', 0.01)
            estado = 'OK' if abs(valor) <= tol else 'DIFERENTE'
            resumen[estado] += 1
            filas.append((ident['id'], esc, fmt(valor), '0', '-', estado))

    print('# Validación de fórmulas\n')
    print(f"- Cumplen: {resumen['OK']}")
    print(f"- No cumplen: {resumen['DIFERENTE']}")
    print(f"- No evaluables: {resumen['NO_EVALUABLE']}\n")
    print('| Cálculo | Escenario | Calculado | Reportado | Diferencia | Estado |')
    print('|---|---|---|---|---|---|')
    for fila in filas:
        print('| ' + ' | '.join(str(x) for x in fila) + ' |')
    print('\n## Cómo leer el informe\n')
    print('- DIFERENTE: la fórmula declarada no reproduce la cifra reportada. Revisar la fórmula, el parámetro o el redondeo.')
    print('- Para hallar el parámetro que cuadraría la cifra, despejarlo a mano y agregarlo como nuevo cálculo.')
    print('- Una diferencia dentro de la tolerancia no prueba que la fórmula sea la correcta; solo que reproduce la cifra.')


if __name__ == '__main__':
    main()
