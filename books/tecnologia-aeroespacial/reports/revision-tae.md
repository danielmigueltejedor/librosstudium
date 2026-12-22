# Tecnología Aeroespacial · revisión de la colección de estudio

Se conservan los 25 capítulos, la plantilla común, las figuras y los identificadores antiguos. Los temas de la guía docente siguen siendo la referencia de alcance. Se han contrastado unos apuntes, una colección de problemas y dos copias de un mismo ejercicio de evaluación. Son indicios del tipo de razonamiento y no permiten inferir la frecuencia de preguntas ni validar como oficial una solución particular. No se distribuyen los archivos de terceros.

| Habilidad observada | Desarrollo | Práctica original | Simulacro |
|---|---|---|---|
| Referencia de altura, ISA, viento, flotación | 3–5 | P01–05, P13, P31, P40 | 1, 6, 8 |
| Flujo, Pitot, Reynolds, onda y presión local | 6–9 | P06–12, P38–39, P41 | 1, 8 |
| Polar, geometría, incidencia y restricciones de vuelo | 9–12 | P14–26, P42–45 | 2, 3, 7, 9 |
| Aeropuertos, navegación y órbitas | 13–15 | P27–28, P36–37 | 3, 6 |
| Hélice, disco, vuelo axial y potencia | 18–19 | P46–50 | 10 |
| Cilindrada, presión media, régimen y par | 18 | P34, P51–53 | 4, 11 |
| Reactores, combustible, derivación y potencia extraída | 19, 23 | P35, P54–58 | 4, 11 |
| Tobera, impulso, etapas y maniobras | 15, 20 | P29, P59–63 | 3, 4, 12 |
| Estructura, materiales, sistemas e integración | 16–17, 21–25 | P30, P32–33 y casos de capítulo | 3, 5 |

La relación entre la cuerda del ensayo y la raíz del ala, la descomposición del coeficiente cuadrático y la referencia de cada pérdida de empuje deben quedar definidas. El capítulo 11 analiza la falta de solución con un ejemplo alternativo. P43 y S7 usan datos originales y estados bien definidos. El planeo se evalúa con motores parados. Estos modelos simplificados solo tienen finalidad académica.

## Reproducción y alcance

Desde esta carpeta, ejecutar `python3 scripts/ampliacion.py` para regenerar P38–P63, S7–S12 y sus correcciones. El código comprueba relaciones de cierre y límites en los casos generados. Los 37 problemas anteriores mantienen sus datos y valores de referencia en el banco histórico. La redacción revisada está en `latex/problemas.tex`. La compilación de los tres volúmenes se invoca desde la raíz con `python3 scripts/build-studium-books.py tecnologia-aeroespacial`. Revisar editorialmente antes de calificar estos materiales como validados por un especialista. La coincidencia numérica no valida la idoneidad del modelo.

## Fuentes de contraste complementarias

- NASA Glenn sobre [Mach](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/role-of-the-mach-number/), [resistencia inducida](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/induced-drag-coefficient/) y [planeo](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/glide-angle/).
- NASA Glenn sobre [hélices](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/propeller-thrust/), [turbofán](https://www.grc.nasa.gov/WWW/k-12/VirtualAero/BottleRocket/airplane/turbfan.html), [gasto másico](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/mass-flow-rate-equations/) y [empuje de cohetes](https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/rocket-thrust-equation/).
- MIT OpenCourseWare, [Unified Engineering, Propulsion](https://ocw.mit.edu/ans7870/16/16.unified/propulsionS04/UnifiedPropulsion3/UnifiedPropulsion3.htm).
