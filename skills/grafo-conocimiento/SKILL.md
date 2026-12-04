---
name: grafo-conocimiento
description: Construir y consultar un grafo de conocimiento sobre un corpus grande de documentos (muchos artículos, informes, notas o código) con Graphify, para responder preguntas entre documentos sin cargar todo el texto en contexto. Usar cuando haya muchos archivos o preguntas repetidas sobre el mismo corpus. No usar para un solo documento: para eso sirve la ruta de revisión.
---

# Grafo de conocimiento con Graphify

Skill envoltorio. No copia el código de Graphify: usa la herramienta externa (Apache 2.0, Graphify-Labs). Ver `../NOTICE.md`.

## Cuándo sí

- El corpus tiene decenas de documentos o es desconocido (por ejemplo, todos los papers consultados para una tesis).
- Se harán muchas preguntas sobre el mismo corpus.
- La pregunta requiere enlaces que una búsqueda de texto no ve: un concepto que aparece en un paper y en un informe distinto, o relaciones entre comunidades de documentos.

## Cuándo no

- Un solo documento o un par de archivos: usar `ruta-revision`.
- Una búsqueda puntual ("¿dónde aparece X?"): `grep` y lectura directa son más baratos.
- Si el grafo no existe y solo hace falta una respuesta: responder directo y ofrecer construir el grafo.

## Instalación

```bash
uv tool install graphifyy     # o: pipx install graphifyy
```

## Uso básico

```bash
graphify CARPETA_DEL_CORPUS                 # construye el grafo y el informe
graphify query "¿Qué hallazgos se contradicen sobre X?"
graphify path "CBDC" "Competencia bancaria"
graphify explain "NombreDelNodo"
graphify CARPETA --update                   # solo archivos nuevos o cambiados
```

Los resultados quedan en `graphify-out/`. Si ese archivo `graph.json` existe, consultarlo antes de volver a construir.

## Costo y advertencias

- El análisis de código es rápido. El análisis semántico de documentos, papers e imágenes usa el modelo sobre cada archivo: puede tardar minutos y consumir muchos tokens. Calcular el costo con un subconjunto antes de procesar todo.
- La eficiencia en tokens es la afirmación del proyecto. Sus propias cifras de referencia están en su `BENCHMARKS.md`. No se han verificado en este repositorio; medir en el propio corpus antes de confiar en ellas.
- Las aristas marcadas como INFERRED o AMBIGUOUS son hipótesis del sistema. Verificarlas en el texto original antes de citarlas (`verificacion-de-fuentes`).
- No subir a la herramienta documentos con datos personales o confidenciales sin revisar el destino del procesamiento.

## Integración con la ruta

1. Construir el grafo del corpus de referencias (artículos, notas, informes).
2. Usar `query` para encontrar fuentes candidatas a cada afirmación del documento a revisar.
3. Confirmar cada cita en el texto original con `verificacion-de-fuentes`.
