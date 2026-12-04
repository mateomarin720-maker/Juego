# Metodología de validación de documentos académicos

Esta es la guía de validación de un borrador (tesis, anteproyecto o artículo). Se aplica en el orden de las cuatro etapas. No avanzar a la siguiente etapa con errores abiertos de la anterior sin anotarlos.

Cada etapa produce una lista de hallazgos con cita exacta del texto, ubicación (sección, página o línea) y una corrección propuesta. Ningún hallazgo sin cita.

---

## Etapa 1. Cifras y cálculos

Objetivo: confirmar que los números del texto, de las tablas y del modelo son coherentes y reproducibles.

- [ ] Recalcular cada cambio porcentual con los valores reportados.
- [ ] Verificar que los totales sean la suma o el producto de los componentes.
- [ ] Comprobar las identidades contables (por ejemplo, que la riqueza se reparta por completo entre activos).
- [ ] Confirmar que el spread y los cambios en puntos básicos coincidan con las tasas reportadas.
- [ ] Recalcular al menos una ecuación de beneficio o de equilibrio con los parámetros declarados. Si no cuadra, calcular el parámetro implícito.
- [ ] Revisar signos y magnitudes. Un valor negativo o una magnitud fuera de rango debe explicarse.
- [ ] Verificar que cada parámetro tenga fuente o se marque como supuesto.
- [ ] Confirmar que las cifras del texto coinciden con las tablas y los gráficos.

Herramienta: `chequeo-consistencia-modelo`. Para documentos sin modelo, revisar solo las cifras del texto y de las tablas.

---

## Etapa 2. Estructura, forma y fondo

Objetivo: revisar que el documento esté completo, bien organizado y que sus conclusiones correspondan a la evidencia.

### 2a. Estructura

- [ ] Están todas las secciones esperadas: problema, pregunta, hipótesis, objetivos, justificación, metodología, resultados, conclusiones, referencias.
- [ ] Los objetivos específicos corresponden a la metodología.
- [ ] La metodología explica cómo se responde cada objetivo.
- [ ] Las referencias internas (tablas, figuras, anexos, capítulos, ecuaciones) existen y están numeradas de forma coherente.
- [ ] El estado del documento es coherente: en una propuesta no se presentan resultados definitivos como hallazgos.

### 2b. Forma

- [ ] Ortografía, gramática y concordancia.
- [ ] Espacios dobles, paréntesis sin cerrar y palabras repetidas.
- [ ] Variantes de término usadas de forma consistente.
- [ ] Títulos de tablas y figuras con formato uniforme.

### 2c. Fondo

- [ ] La hipótesis puede contrastarse con los resultados que se presentan.
- [ ] Las conclusiones no superan lo demostrado (por ejemplo, "demuestra" frente a "ilustra").
- [ ] Los supuestos del modelo o del diseño se declaran y se discuten.
- [ ] La dirección de los resultados se discute frente a la literatura citada, incluidos los hallazgos contrarios.
- [ ] Las limitaciones están declaradas.

Herramientas: `ruta-revision` (chequeo mecánico y referencias internas), `revision-documento-academico` (fondo).

---

## Etapa 3. Normas APA

Objetivo: comprobar que las citas y la lista de referencias sigan la norma de la institución o de APA 7.ª edición.

- [ ] Las citas entre paréntesis usan el formato autor, año (y "y" o "&" según la guía que aplique).
- [ ] "et al." se usa desde la primera cita cuando hay tres o más autores.
- [ ] El punto va después del paréntesis de cierre.
- [ ] Las citas textuales llevan número de página.
- [ ] La lista de referencias está en orden alfabético y con sangría francesa.
- [ ] Los DOI aparecen como `https://doi.org/...`, no como `doi:`.
- [ ] Mayúsculas de títulos y cursivas en revistas, libros y volúmenes.
- [ ] Las fechas aparecen en todas las entradas, o se usa "n.d.".

Herramienta: `formato-apa7`. El script de la ruta marca los casos mecánicos (DOI en formato antiguo, "&" dentro de citas en texto en español, etc.).

---

## Etapa 4. Bibliografía

Objetivo: comprobar que cada cita tiene entrada y que cada entrada se usa, y que las fuentes existen y respaldan lo que se les atribuye.

- [ ] Cada cita del texto tiene una entrada en la lista de referencias.
- [ ] Cada entrada de la lista se cita en el texto.
- [ ] El año de la cita coincide con el de la entrada.
- [ ] No hay entradas duplicadas.
- [ ] Los DOI resuelven a la fuente correcta.
- [ ] Las fuentes clave existen y su hallazgo se describe bien (dirección y contexto).
- [ ] Las fuentes no académicas se usan solo para datos institucionales, no para afirmaciones técnicas.

Herramientas: `concordancia-bibliografia` (script), `verificacion-de-fuentes` (sentido de la cita).

---

## Entregable

Un informe con las cuatro etapas, en este orden:

1. Cifras y cálculos: hallazgos y fórmula recalculada.
2. Estructura, forma y fondo: hallazgos por subsección (2a, 2b, 2c).
3. Normas APA: hallazgos.
4. Bibliografía: hallazgos de concordancia y de verificación de fuentes.

Al final, limitaciones: qué no se pudo verificar y por qué.
