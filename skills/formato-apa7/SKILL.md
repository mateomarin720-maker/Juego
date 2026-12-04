---
name: formato-apa7
description: Revisar y corregir citas y referencias en formato APA 7.ª edición (citas en el texto, lista de referencias, DOI, casos especiales). Usar cuando el usuario pida dar formato APA, corregir una bibliografía APA o revisar si las citas siguen la norma.
---

# Formato APA 7

Basado en el skill `apa-style-citation` de romanmesicek/agent-skills (licencia MIT), reescrito y reducido. Ver `../NOTICE.md`. Para casos no cubiertos, consultar el manual oficial de APA 7.ª edición (2019) o la guía de la institución.

## Citas en el texto

| Autores | Entre paréntesis | Narrativa |
|---|---|---|
| 1 | (Smith, 2023) | Smith (2023) |
| 2 | (Smith & Jones, 2023) | Smith y Jones (2023) |
| 3 o más | (Smith et al., 2023) | Smith et al. (2023) |
| Institución (primera vez) | (Banco de la República [BanRep], 2023) | Banco de la República (BanRep, 2023) |
| Institución (siguientes) | (BanRep, 2023) | BanRep (2023) |
| Sin autor | ("Título breve", 2023) | "Título breve" (2023) |

Reglas:

- En textos en español, la conjunción entre autores se escribe "y" también entre paréntesis. Confirmar con la guía de la institución antes de aplicar "&".
- "et al." se usa desde la primera cita cuando hay tres o más autores.
- El punto va después del paréntesis de cierre: `... al final de la oración (Smith, 2023).`
- Varias fuentes entre paréntesis: orden alfabético, separadas por punto y coma: `(Adams, 2020; Chen, 2019)`.
- Mismo autor y mismo año: añadir letras (2023a, 2023b) y ordenar por título en la lista.
- Las citas textuales llevan número de página: `(Smith, 2023, p. 45)`.
- Citas en bloque (40 o más palabras): sin comillas, con sangría, y el punto antes de la cita: `... fin del texto citado. (Smith, 2023, p. 45)`.

## Lista de referencias

- Título: "Referencias" en negrita y centrado.
- Orden alfabético por apellido del primer autor.
- Sangría francesa de 1,27 cm (0,5 pulgadas).
- Cada entrada tiene autor, fecha, título y fuente.
- Títulos de artículos y libros en mayúscula inicial solo en la primera palabra y nombres propios ("sentence case"). Nombres de revistas en mayúsculas iniciales de cada palabra, y el volumen en cursiva.
- DOI en formato `https://doi.org/10.xxxx/xxxxx`. No usar `doi:` ni `DOI:`. No poner punto después del DOI o la URL.
- No incluir la ciudad de la editorial (APA 7 no la pide).
- Omitir "Recuperado de" salvo que haya fecha de recuperación en contenidos que cambian.
- Omitir la URL de bases de datos comunes (JSTOR, ProQuest) cuando hay DOI.

### Ejemplos

- Artículo: `Apellido, A. A., & Apellido, B. B. (Año). Título del artículo en mayúscula inicial. *Nombre de la revista, volumen*(número), páginas. https://doi.org/xxxx`
- Libro: `Apellido, A. A. (Año). *Título del libro en mayúscula inicial*. Editorial.`
- Capítulo: `Apellido, A. A. (Año). Título del capítulo. En E. E. Editor (Ed.), *Título del libro* (pp. xx-xx). Editorial.`
- Documento institucional: `Organización. (Año). *Título del documento*. URL`
- Working paper: `Apellido, A. (Año). *Título* (Working Paper n.º xx). Institución. URL`

## Casos especiales

- Fuente secundaria: en el texto `(Rabbitt, 1982, citado en Lyon et al., 2014)`; en la lista solo Lyon, la fuente leída.
- Comunicación personal: solo en el texto, sin entrada en la lista.
- Traducción: `Freud, S. (1961). *El yo y el ello* (J. Strachey, trad.). Norton. (Obra original publicada en 1923)`; en el texto `(Freud, 1923/1961)`.
- Artículo retractado: indicar la retractación al final de la entrada.

## Lista de comprobación

1. Cada cita en el texto tiene entrada en la lista, y viceversa.
2. "&" solo en paréntesis (o "y" en textos en español, según la guía).
3. Punto después del paréntesis de cierre.
4. DOI como URL `https://doi.org/`.
5. Mayúsculas de títulos según el tipo de fuente.
6. Cursiva en títulos de libros, revistas y volumen.
7. Alfabetización de la lista y sangría francesa.
8. Años coherentes entre texto y lista, incluidas las letras a/b.

## Qué no hacer

- No completar datos de memoria. Si falta un dato, señalarlo y pedir la fuente.
- No cambiar el contenido de la cita al corregir el formato.
- No aplicar reglas de otra edición de APA sin avisar.
