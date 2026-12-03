# Test 8 - Diagnóstico de fuga de información

## Identificación

* Estudiante: Emilio Catalán Contreras
* Asignatura: Herramientas Computacionales para Ingeniería II
* Unidad: 4
* Fecha: 03-12-2026

## Objetivo

Identificar y corregir los riesgos de fuga de información
presentes en el procedimiento original, considerando la
separación por grupos y el escalamiento de las variables.

## Datos utilizados

El archivo original contiene 60 registros correspondientes
a 12 vigas con cinco casos de carga cada una.

Los datos son sintéticos analíticos con cortante y no
corresponden a simulaciones realizadas en MAPDL.

## Archivos principales

* datos\_vigas\_test08.csv: datos originales del profesor.
* pipeline\_para\_auditar.py: código original defectuoso.
* pipeline\_corregido.py: procedimiento corregido.
* T08\_CatalanEmilio.ipynb: desarrollo en Google Colab.
* comparacion\_EB.csv: comparación con Euler-Bernoulli.
* control\_resultados.csv: resultados de las comprobaciones.
* informe/main.tex: fuente LaTeX del informe técnico.
* informe/referencias.bib: bibliografía del informe.
* T08\_CatalanEmilio.pdf: informe técnico compilado.

## Entorno de ejecución

* Google Colab
* Python 3.13.18
* NumPy 2.4.6
* Pandas 2.2.3
* Scikit-learn 1.6.1

## Instrucciones de ejecución

Ubicar el archivo CSV original y el script corregido
en una misma carpeta.

Ejecutar desde la terminal:

&#x20;   python pipeline\_corregido.py


En Google Colab se puede ejecutar mediante:

&#x20;   !python pipeline\_corregido.py


El procedimiento genera los archivos comparacion\_EB.csv
y control\_resultados.csv.

## Parámetros utilizados

* test\_size = 0.2
* random\_state = 7
* Unidad de agrupación: beam\_id
* Variable objetivo: delta\_mm

## Resultados

* Registros de entrenamiento: 45.
* Registros de prueba: 15.
* Vigas compartidas originalmente: 8.
* Vigas compartidas después de corregir: 0.
* Registros utilizados por el escalador: 45.
* RMSE de Euler-Bernoulli: 0.023987 mm.

Las pruebas automáticas se ejecutaron correctamente.

## Limitaciones

La referencia de Euler-Bernoulli desprecia la deformación
por cortante. La comparación no constituye una validación
experimental ni una evaluación de una red neuronal.

## Fuentes

* Presentación U4L1.
* Presentación U4L2.
* Material original del Test 8.

## Declaración de uso de IA

Se utilizó ChatGPT como apoyo para interpretar la consigna,
organizar el código, implementar las correcciones y redactar
la documentación.

Las sugerencias se contrastaron con el material de clases
y los resultados se comprobaron mediante la ejecución
del código y las pruebas automáticas en Google Colab.

