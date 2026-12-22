# Talleres y pruebas de práctica de Studium

Los tres volúmenes de cada asignatura incorporan una unidad de aplicaciones. Los datos son supuestos didácticos, los enunciados son originales y los tiempos y repartos de puntos son orientativos. Se mantienen los ejercicios y los modelos de simulacro anteriores. Los talleres adicionales quedan fuera de los recuentos históricos del banco de problemas.

## Registro de contraste

Se consultaron en Wuolah los siguientes materiales de estudiantes para identificar tipos de razonamiento. Las páginas son las del PDF descargado, incluida la portada. Las referencias de otras universidades sirven para comparar métodos. Ningún documento se atribuye al profesorado ni se incorpora a la distribución.

| Asignatura | Material de contraste y localización | Fundamento y aplicación nueva |
| --- | --- | --- |
| Mecánica de Fluidos | EXAMEN-ORDINARIA-2025.pdf, p. 2, ULe | Balances de fuerzas y potencia, aceleración material, tensiones en coordenadas cilíndricas y semejanza. Se separan las hipótesis de potencia y tracción constantes. |
| Mecánica de Vuelo | MDV-Ejercicios-y-examenes-resueltos.pdf, muestra de pp. 2, 10, 26, 40 y 52, ULe | Capítulos 7–12 y 15–16. Intersección de límites, planeo, viento y balance inverso de combustible. |
| Materiales y Mantenimiento de Motores | Ejercicios-materiales.pdf, pp. 2, 4 y 10, y preguntas-de-teoria.pdf, preguntas iniciales, ULe | Capítulos 3–5 y 9. Fractura lineal, interpolación e inversión de la curva de fatiga, fluencia y preguntas de diagnóstico. |
| Teoría de Estructuras | Celosia-Portico-Viga-Continua-Estructuras-Ejercicios-Resueltos-UPCT.pdf, apartados de rigidez, nudos y compatibilidad, UPCT | Capítulos de flexión y energía. Se derivan la flexibilidad de un voladizo y la rigidez al giro de una barra sin traslaciones. El material externo no demuestra el formato de examen de León. |
| Motores Cohete | TEMA-15-ROCKET-VEHICLE-DYNAMICS-AND-PERFORMANCE.pdf, secciones sobre prestaciones y escalonamiento restringido, ULe | Capítulos 25–27. Se distinguen las razones de carga por su denominador y se comprueba la viabilidad mediante la fracción de masa retenida. |

## Reproducción

Ejecutar desde la raíz con Python 3 y las dependencias de compilación habituales del proyecto.

```sh
python3 scripts/verificar-aplicaciones.py
python3 scripts/build-studium-books.py
python3 scripts/verificar-coleccion.py
```

La primera prueba recalcula casos seleccionados con las hipótesis indicadas en el texto. La segunda genera los PDF y sus informes. La tercera comprueba la integridad de los 21 documentos, sus entradas editoriales comunes, el texto y sus límites de página. Las comprobaciones del autor no sustituyen la revisión académica independiente ni certifican una cobertura completa de futuros exámenes.
