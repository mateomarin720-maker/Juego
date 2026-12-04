---
name: chequeo-consistencia-modelo
description: Verificar un modelo económico o numérico en etapas con puntos de control: revisar supuestos y parámetros, recalcular las cifras reportadas con las fórmulas, comprobar identidades contables y signos, y probar sensibilidad. Usar cuando un documento presente tablas de resultados de un modelo o simulación, o cuando haya que validar derivaciones.
---

# Chequeo de consistencia de un modelo

Inspirado en el flujo por etapas con puntos de control de amatray (sin licencia publicada; redactado de nuevo). Ver `../NOTICE.md`.

## Validación automática de fórmulas

Para comprobar si las fórmulas declaradas reproducen las cifras reportadas, usar `scripts/validar_formulas.py` con una especificación JSON (constantes, escenarios, cálculos con su cifra reportada y tolerancia, identidades). Ejemplo de uso:

```bash
python3 -I skills/chequeo-consistencia-modelo/scripts/validar_formulas.py especificacion.json > validacion.md
```

El script no valida el modelo: solo indica si cada fórmula declarada reproduce la cifra reportada.

## Etapas

Cada etapa termina con una nota de lo verificado. No avanzar a la siguiente con errores abiertos sin anotarlos.

### Etapa 1. Supuestos y parámetros

- Listar cada parámetro con su valor, unidad y fuente. Marcar los que no tengan fuente.
- Anotar los supuestos estructurales: número de agentes, competencia, restricciones de balance, forma funcional de demanda y costos.
- Señalar qué parámetros son exógenos y cuáles endógenos.

### Etapa 2. Relaciones algebraicas entre resultados

Verificar con los valores reportados:

- Spread = tasa activa − tasa de captación.
- Cambio en puntos básicos = diferencia de tasas × 100 si están en porcentaje.
- Totales = número de agentes × valor individual.
- Cambio porcentual = escenario / base − 1.

### Etapa 3. Identidades contables

- Si la riqueza o los recursos se reparten entre activos, la suma debe igualar el total. Si no cuadra, identificar el activo faltante.
- Si un agregado se define como suma de individuales, comprobarlo.

### Etapa 4. Recalcular una ecuación clave

- Recalcular al menos una cifra por resultado con los parámetros reportados.
- Si la forma funcional no está explícita, probar la variante más natural, decir cuál se usó y reportar la diferencia relativa.
- Calcular el parámetro implícito que haría cuadrar la cifra reportada. Si es distinto del parámetro declarado, es un hallazgo.

### Etapa 5. Signos y magnitudes

- Un valor negativo donde los datos del mismo país o región son positivos debe explicarse.
- Comparar magnitudes con rangos empíricos. Si un resultado es mucho mayor que lo que sugiere la literatura, anotarlo.
- Si el modelo predice un signo y la literatura reporta el contrario, anotar la discrepancia y el supuesto que la explica.

### Etapa 6. Sensibilidad

- Variar los parámetros con mayor incidencia (número de agentes, elasticidades, costos, tasas) en rangos razonables.
- Comprobar si el signo del resultado principal se mantiene. Si no, es un resultado frágil y debe decirse.

### Etapa 7. Documentación

Tabla con cada verificación: etapa, qué se revisó, valor calculado, valor reportado, diferencia y conclusión.

## Señales de alerta

- Cifras que cambian por una proporción distinta a la que implica el parámetro que las causa.
- Resultados que solo cuadran con un parámetro implícito distinto del declarado.
- Escenarios descritos como exógenos que luego se presentan como resultados endógenos.
- Calibraciones sin fuente o con fuente que describe lo contrario.

## Reglas

- Reportar las inconsistencias al autor; no corregir el modelo por cuenta propia.
- Si la forma funcional es ambigua, decirlo antes de concluir que hay un error.
- Redondear con cuidado: una diferencia menor al 0,5% no es un error por sí sola.
