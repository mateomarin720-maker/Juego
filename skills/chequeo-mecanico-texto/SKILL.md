---
name: chequeo-mecanico-texto
description: Revisión mecánica rápida de un texto académico. Detecta erratas, problemas gramaticales, cifras que no coinciden entre texto y tablas, referencias cruzadas rotas y afirmaciones que superan la evidencia citada. Usar como primer paso antes de una revisión completa, o cuando solo se pidan correcciones de forma.
---

# Chequeo mecánico de texto

Basado en el flujo de tres pasos de claesbackman (MIT). Ver `../NOTICE.md`. Este chequeo encuentra errores, no emite juicios sobre la contribución.

## Entradas

- Texto completo del documento.
- Tablas y figuras, idealmente con sus cifras en texto legible.
- Lista de archivos que forman el documento final (excluir borradores o notas).

## Tres revisiones en paralelo

Si hay un entorno que permita agentes en paralelo, asignar una revisión a cada uno. Si no, hacer las tres en secuencia.

### A. Ortografía y gramática

- Errores de ortografía, especialmente nombres propios, instituciones y términos técnicos.
- Concordancia sujeto-verbo y de género; tiempos verbales (presente para lo que los resultados muestran, pasado para lo que se hizo).
- Palabras que se confunden (afecto/efecto, principio/principal, etc.).
- Coherencia entre español e inglés en el mismo documento (variantes, comillas, abreviaturas).
- Frases que requieren relectura: citar la frase y proponer una versión clara.

### B. Consistencia interna

- Cifras del texto frente a las tablas y viceversa. Anotar el valor de cada lado.
- Nombres de variables y parámetros que cambian de nombre a lo largo del texto.
- Referencias cruzadas a secciones, tablas, figuras, ecuaciones y anexos: que existan y que apunten a lo correcto.
- Porcentajes y cambios: recalcular cada uno con los valores reportados.
- Fechas, periodos y unidades.

### C. Afirmaciones sin sustento

- Frases que afirman resultados, causalidad, magnitudes o consenso sin cita ni dato.
- Frases que citan una fuente para algo que la fuente no dice (en ese caso, remitir a `verificacion-de-fuentes`).
- Lenguaje que sobrepasa lo demostrado: "demuestra", "prueba", "determina con rigor" cuando el análisis es ilustrativo.

## Reglas de precisión

- Toda observación cita el texto exacto, con archivo y sección.
- No inventar lo que una tabla "debería" contener. Si no se puede leer el valor, omitirlo.

## Salida

Lista numerada con: ubicación, texto citado, problema y corrección propuesta. Separar por categoría (ortografía, consistencia, sustento).

## Errores frecuentes

- Marcar como error variantes ortográficas válidas.
- Reportar cifras que coinciden por redondeo.
- Ignorar errores de estilo que se repiten muchas veces (agrupar en una sola observación con todas las ubicaciones).
