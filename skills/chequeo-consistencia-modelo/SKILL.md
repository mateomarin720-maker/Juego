---
name: chequeo-consistencia-modelo
description: Recalcular las cifras de un modelo económico o numérico con los parámetros y fórmulas reportados, y detectar incoherencias (utilidades, identidades de balance, signos, cambios porcentuales). Usar cuando un documento presente tablas de resultados de un modelo o simulación.
---

# Chequeo de consistencia de un modelo

## Entradas

- Lista de parámetros con sus valores.
- Ecuaciones o descripción del modelo (si faltan, el chequeo se limita a relaciones algebraicas entre resultados).
- Tablas de resultados por escenario.

## Procedimiento

1. **Verificar relaciones algebraicas entre resultados reportados.** Por ejemplo:
   - Spread = tasa activa − tasa de captación.
   - Cambio en puntos básicos = diferencia de tasas × 10 000 (si se expresan en porcentaje, ×100 para puntos básicos).
   - Totales = número de agentes × valor individual.
   - Cambio porcentual = valor del escenario / valor base − 1.
2. **Verificar identidades contables.** Por ejemplo, si la riqueza se reparte entre activos, la suma debe igualar el total. Si no cuadra, buscar qué activo falta.
3. **Recalcular una ecuación clave con los parámetros reportados.** Si la forma funcional no está clara, probar la variante más natural y registrar la diferencia. Reportar:
   - Valor calculado, valor reportado y diferencia relativa.
   - Costo o parámetro implícito que haría cuadrar la cifra.
4. **Revisar signos y magnitudes.** Un valor negativo donde la intuición o los datos observados indican positivo debe explicarse. Comparar magnitudes con rangos empíricos del mismo país o región.
5. **Probar la sensibilidad.** Variar los parámetros con mayor incidencia (número de agentes, elasticidades, costos) y ver si el signo del resultado se mantiene.
6. **Documentar el chequeo.** Incluir una tabla con cada verificación, el resultado y la conclusión.

## Señales de alerta

- Cifras que cambian por una proporción distinta de la que indica el parámetro que las causa.
- Resultados que solo cuadran con un parámetro implícito distinto del reportado.
- Escenarios que se describen como "exógenos" y luego se presentan como resultados "endógenos".
- Calibraciones sin fuente.

## Errores frecuentes

- Recalcular con redondeo excesivo y concluir que hay error donde solo hay diferencia menor al 0,5%.
- Suponer la forma funcional sin decirlo.
- Corregir el modelo en lugar de reportar la inconsistencia al autor.
