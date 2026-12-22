# Edición unificada de Turbomáquinas

Los tres manuscritos de `books/turbomaquinas/publication` son las entradas de la compilación habitual. El generador de esta carpeta permite repetir la revisión del banco original y detectar diferencias sin sobrescribir ninguna edición. Requiere Python 3.10 o posterior y el historial de Git que contiene la revisión de partida `951ac8eccf260de89005f76d6d7532305b2e0a11`.

Desde la raíz del repositorio se ejecuta `python3 scripts/turbomaquinas-revision/reproducir.py`. En una copia sin historial se puede añadir `--base RUTA` con la carpeta de los tres manuscritos de partida.

- `cases` contiene las decisiones de resolución de los 150 problemas originales. El contraste usa el banco numérico de la asignatura. Se vuelven a evaluar 367 pasos y se comprueban 855 expresiones dimensionales entre ambas versiones.
- `teoria.json`, `mapa.tex` y `engine/manual.tex` reúnen explicaciones y criterios de elección del modelo.
- `engine` aporta los casos adicionales y sus controles. El cuaderno suma 176 problemas y el volumen de simulacros incluye 12 pruebas con 37 ejercicios. Se conservó la portada original de simulacros, cuyo subtítulo se refiere a los seis primeros.
- `edit.py` y `sims.py` generan los manuscritos. Si cambia un libro de forma deliberada, hay que reflejar la edición en los generadores antes de repetir la comparación.

## Diseño y control de la colección

Los siete proyectos comparten portada, tipografía y contenedores en `shared/latex/studium-{cover,typography,editorial}.tex`. El diseño interior se reconstruyó tomando como referencia los PDF anteriores. Los desarrollos numéricos quedan integrados en cada resolución.

Después de compilar las siete asignaturas con `python3 scripts/build-studium-books.py <asignatura>`, se ejecuta `python3 scripts/verificar-coleccion.py` desde la raíz con qpdf y pdftotext disponibles. El informe queda en `dist/studium/quality.json`. Se cotejan las huellas de las tres plantillas y de los PDF con los informes de compilación. Se examinan la integridad del PDF, la portada, las páginas sin texto y las palabras fuera de la hoja. La revisión local sumó 2.585 páginas en 21 libros. Estas pruebas no detectan todos los solapamientos ni garantizan por sí solas la corrección física de cada hipótesis.
