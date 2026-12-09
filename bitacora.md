# Bitácora AI-Mastery - Plan 24 meses / 624 horas

## HORA 6 - Revisión EDA + 3 aprendizajes
Fecha: 04/11/2026
Archivos verificados: datasets/finanzas_mensuales.csv, notebooks/02_analisis_exploratorio.ipynb

### Lo que verifiqué
- `df` es el DataFrame, la tabla de finanzas cargada en pandas. Es como el Excel en código.
- `df.shape` me dice el número de filas y columnas de mi df. En mi caso 10 meses y 4 columnas.
- `df.isnull().sum()` me dice si hay huecos en mi df. En mi caso 0 en todo, todas las celdas están ocupadas.

### Mis 3 aprendizajes
1. En mi plan de estudios, sesión equivale a hora. 1 sesión = 1 hora.
2. `Get-ChildItem` sirve para ver qué hay dentro de una carpeta en VS Code. `.venv` es el entorno virtual activo, la cajita aislada donde trabajan las herramientas de este proyecto.
3. Todavía me cuesta escribir todo el código sin IA guiándome. Es natural porque estoy empezando a entenderlo. Primer paso: sentar bases para ir familiarizándome cada vez más.

### Regla IA que estoy usando
Primero pienso yo, después pido pista a la IA, después verifico ejecutando. Nunca acepto código sin explicarlo.
## HORA 7 - Semana 02 · NumPy y arreglos - COMPLETADA 05/11/2026

Práctica: Creé mi primer arreglo a = np.array([10, 20, 30, 40, 50]) con NumPy 2.5.4.
Verifiqué a.shape = (5,), a.dtype = int64, a.sum() = 150.
Operaciones: a + 10 = [20, 30, 40, 50, 60], a * 2 = [20, 40, 60, 80, 100], a.mean() = 30.0.

Aprendizajes:
1. Aprendí que un arreglo es una estructura de datos, en el caso de NumPy sin comas.
2. Aprendí que NumPy sirve para la computación científica.
3. Todavía me cuesta las entradas a la terminal vía New Terminal, pero ya me automatizaré al respecto.

IA: Pedí guía paso a paso a Meta AI, ejecuté cada comando en mi entorno y verifiqué los resultados yo mismo.
## HORA 8 - Semana 02 · NumPy y arreglos - COMPLETADA 09/11/2026

Práctica guiada: Ejemplo de finanzas con NumPy.
Creé ingresos = np.array([1200, 1350, 1100, 1500, 1400]) y gastos = np.array([900, 1000, 950, 1100, 1050]).
Calculé ahorro = ingresos - gastos y salió [300 350 150 400 350].
Verifiqué ahorro.sum() = 1550 (total ahorrado en 5 meses) y ahorro.mean() = 310.0 (promedio por mes).
Entendí int64 = entero en 64 bits sin decimales, float64 = número con decimales en 64 bits, con unos 15 dígitos de precisión, no 64 decimales.

Aprendizajes:
1. Aprendí que NumPy se puede usar a la manera de nuestro ejemplo guiado en finanzas.
2. Aprendí que for no es necesario en estos casos porque aunque trabajamos con Python, tenemos las ventajas de abreviación de trabajo de NumPy para estos casos.
3. Todavía me cuesta cosas elementales como discernir que podía usar la terminal sin incidencia en lo que llamaste el editor, que espero que se me grabe en la memoria, que así se llama precisamente ese sector de VS Code.

IA: Pedí guía paso a paso a Meta AI, ejecuté cada comando en mi entorno y verifiqué los resultados yo mismo.
## HORA 9 - Semana 02 · NumPy y arreglos - COMPLETADA 09/11/2026

Práctica sin copiar: Ventas de tienda con NumPy.
Creé ventas = np.array([250, 400, 180, 500, 320, 280]).
Verifiqué ventas.sum() = 1930 (total), ventas.mean() = 321.666... (promedio), ventas.max() = 500 (mayor), ventas.min() = 180 (menor).
Verifiqué ventas > 300 = [False True False True True False] y (ventas > 300).sum() = 3 días mayores a 300.
Errores que aprendí: mean(ventas) solo da NameError porque mean solo no existe, tiene que ser ventas.mean(). ventas.ventas da AttributeError porque es ventas una sola vez.

Aprendizajes:
1. Aprendí que sum() es de Python, pero que .sum() es de NumPy.
2. Aprendí que siguiendo la práctica .max(), .min() y > 300 por ejemplo, generan el máximo, el mínimo y los mayores que 300 en booleanos de un array.
3. Todavía me cuesta en este caso arrancar con el import de NumPy, pero ya empecé a automatizarme al respecto.

IA: Pedí guía paso a paso a Meta AI, resolví la práctica yo mismo sin copiar la solución, ejecuté cada comando en mi entorno y verifiqué los resultados yo mismo.
## HORA 10 - COMPLETADA el 11/11/2026
- Semana 02 · NumPy y arreglos - Sesión 4: Aplicar numpy y arreglos a un pequeño problema.
- Problema de finanzas, resuelto solo:
  ingresos = np.array([1200, 1350, 1100, 1500, 1400])
  gastos = np.array([900, 1000, 950, 1100, 1050])
  ahorro = ingresos - gastos -> [300 350 150 400 350]
  ahorro.sum() -> 1550 total ahorrado
  ahorro.mean() -> 310.0 promedio por mes
  ahorro.max() -> 400 mes que más ahorró
  ahorro.min() -> 150 mes que menos ahorró
  ahorro > 300 -> [False True False True True]
  (ahorro > 300).sum() -> 3 meses ahorraron más de 300
- Mis 3 aprendizajes HORA 10:
    1. Aprendí a automatizarme más, usando .max(), .min() y sobre todo (ahorro > 300).sum().
    2. Hice el problema completo de ahorro, total, promedio, mayor, menor y cuántos meses superaron 300.
    3. En la terminal me siguió costando ingresar a .venv.
    ## HORA 11 - COMPLETADA el 11/11/2026
- Semana 02 · NumPy y arreglos - Sesión 5: Consolidación de NumPy y manejo de arreglos.
- Problema A - Finanzas nuevas, resuelto solo:
  ingresos = np.array([3000, 3500, 3200, 4000, 3800])
  gastos = np.array([2100, 2400, 2200, 2600, 2500])
  ahorros = ingresos - gastos -> [900 1100 1000 1400 1300]
  ahorros.sum() -> 5700 total ahorrado
  ahorros.mean() -> 1140.0 promedio por mes
  ahorros.max() -> 1400 mes que más ahorró
  ahorros.min() -> 900 mes que menos ahorró
  ahorros[ahorros > 1000] -> [1100 1400 1300] = seleccionar cuáles superaron 1000
- Problema B - Ventas nuevas, resuelto solo:
  ventas = np.array([1200, 1800, 950, 2200, 1600, 800])
  ventas.sum() -> 8550 total
  ventas.mean() -> 1425.0 promedio
  ventas.max() -> 2200 venta más alta
  ventas[ventas > 1500] -> [1800 2200 1600] = seleccionar cuáles superaron 1500
- Concepto nuevo: seleccionar con máscara. (ahorros > 1000).sum() dice cuántos, ahorros[ahorros > 1000] dice cuáles son.
- Mis 3 aprendizajes HORA 11:
    1. Aprendí a automatizar mis inicios de sesión en VS Code para usar python.
    2. Aprendí el modo de seleccionar información numérica mediante los signos de mayor o menor que.
    3. Estoy aprendiendo que debo coordinar las horas de estudio unificando proyecto de estudio de chatgpt con meta ai.
    Mis 3 aprendizajes HORA 12:
1. Aprendí a hacer un entregable completo en un archivo .py y correrlo desde PowerShell, no solo en notebook.
2. Aprendí que una máscara devuelve True/False, .sum() dice CUÁNTOS y array[mascara] dice CUÁLES.
3. Aprendí a combinar condiciones con & y a usar f-string con {ventas.mean()} para que el texto se actualice solo.
Qué sugerencia de la IA acepté y por qué: Acepté usar {ventas.mean()} en la conclusión porque así no tengo que corregir el número a mano si cambian los datos.
Qué sugerencia rechacé y por qué: No rechacé ninguna, la única sugerencia fue la del f-string y la acepté.
Mis 3 aprendizajes HORA 13:
1. Aprendí a leer un CSV real con pd.read_csv() y guardarlo en df, con mis columnas reales: mes, ingresos, gastos, ahorro.
2. Aprendí que df.shape y df.dtypes son atributos sin paréntesis, y que en pandas 3.1.1 el texto es str, no object.
3. Aprendí que df[df["ingresos"] > 3500] me devuelve filas enteras, y que con & puedo combinar dos condiciones, ej: ingresos > 3500 y ahorro > 800 me dio 3 meses: Junio, Septiembre y Octubre.
HORA 14: Semana 03 · Pandas - Limpieza y orden de datos - COMPLETADA el 18/11/2026
- Archivo: datasets/finanzas_mensuales.csv
- Notebook: notebooks/03_pandas_finanzas.ipynb
- Cargué con: import pandas as pd / df = pd.read_csv("../datasets/finanzas_mensuales.csv")
- El ../ fue necesario porque el notebook está dentro de notebooks/ y tiene que subir un nivel para encontrar datasets/
- 1) Vacíos: df.isnull().sum() -> mes 0, ingresos 0, gastos 0, ahorro 0. No hay valores vacíos.
- 2) Duplicados: df.duplicated().sum() -> np.int64(0). No hay filas duplicadas.
- Al principio puse df.duplicated() y df.sum() en dos líneas separadas y solo me mostró el df.sum(). Aprendí que en el notebook solo muestra la última línea, hay que ponerlo junto: df.duplicated().sum()
- 3) drop_duplicates(): lo revisé, no había nada que borrar porque había 0 duplicados.
- 4) Ordenar: df.sort_values(by="ahorro", ascending=False)
- Al principio puse df.sort_values(900, 4000) y dio error porque sort_values ordena por nombre de columna, no por números sueltos.
- Resultado ordenado de mayor a menor: Abril 900, Junio 900, Septiembre 900, Octubre 900, Enero 800, Agosto 800, Febrero 700, Marzo 700, Mayo 500, Julio 500.
- Verificación: empieza en 900 y termina en 500. Los índices de la izquierda (3, 5, 8, 9...) son los originales, no se borran al ordenar.
- Problemas de hoy: VS Code se actualizó a 1.147 y dejó la terminal en blanco con 4 powershell colgadas. Lo arreglé con PowerShell fuera de VS Code y con Developer: Reload Window para que Jupyter volviera a abrir el notebook.
- Mis 3 aprendizajes HORA 14:
    1. Aprendí que isnull() busca nulos y duplicated() busca los duplicados.
    2. Aprendí que sort_values(by="ahorro", ascending=False) entrega los números de ahorro en orden descendente.
    3. Lo que más me costó hoy fue activar la terminal.
    ## Hora 15 - Consolidación de limpieza y orden de datos
Semana 3 - Pandas

### Repaso Hora 14
- isnull(): busca datos nulos.
- duplicated(): busca datos duplicados.
- drop_duplicates(): elimina los duplicados.
- sort_values(): ordena datos en ascendente o descendente.

### Práctica de hoy
- Verifiqué que df no tenía duplicados: duplicated().sum() = 0
- Creé un duplicado a propósito con df_prueba y verifiqué que había 1 duplicado.
- Eliminé el duplicado con drop_duplicates() y verifiqué que quedó en 0.
- Ordené por ahorro de mayor a menor con sort_values(by='ahorro', ascending=False).
- Mes con mayor ahorro: Abril.

### 3 aprendizajes
1. Aprendí mejor el uso de drop_duplicates() porque se creó un duplicado que se eliminó.
2. Aprendí mejor el uso de ordenar las tablas de mayor a menor, o sea, voy automatizándome en ese sentido.
3. Aprendí algo acerca de crear un duplicado, pero supongo que falta más automatizarme al respecto.
## HORA 16 — Filtrado y selección de datos con Pandas

**Fecha:** 20 de noviembre de 2026
**Archivo:** `datasets/finanzas_mensuales.csv`
**Notebook:** `notebooks/03_pandas_finanzas.ipynb`

### Objetivo
Aprender a seleccionar filas y columnas de un DataFrame y filtrar registros según condiciones.

### Problemas resueltos
1. El Kernel no arrancaba: `Failed to start the Kernel... timeout waiting for the ports`.
   Solución: intentar arrancar con Run y luego reiniciar VS Code.
2. `FileNotFoundError: datasets/finanzas_mensuales.csv`.
   Solución: el notebook está dentro de `notebooks/`, la ruta correcta es `../datasets/finanzas_mensuales.csv`.

### Lo que practiqué
1. Cargar datos:
```python
import pandas as pd
df = pd.read_csv("../datasets/finanzas_mensuales.csv")
df.head()
2. Seleccionar columnas:
df[["mes", "ahorro"]]
3. Filtrar filas con una condición:
df[df["ahorro"] > 700]
4. Combinar condiciones con & (Y):
df[(df["ahorro"] > 700) & (df["ingresos"] > 3500)]
5. Combinar condiciones con | (O):
df[(df["ahorro"] < 600) | (df["mes"] == "Enero")]
Aprendizajes
Para seleccionar columnas se usan doble corchete [[ ]].
Para filtrar filas se usa df[condición].
Cada condición al combinar con & o | va entre paréntesis.
& exige que se cumplan las 2 condiciones, | con que se cumpla 1 basta.
Al filtrar, los índices originales se mantienen (0, 3, 5...), no se renumeran.
## HORA 17 - Operaciones avanzadas con Pandas - Semana 3
Fecha: 25 de noviembre de 2026
Dataset: datasets/finanzas_mensuales.csv
Notebook: notebooks/03_pandas_finanzas.ipynb
Objetivos: Consolidar filtros con condiciones múltiples, practicar AND (&) y OR (|), aplicar isin(), aprender between(), combinar filtros con selección de columnas.
Ejercicios realizados:
- AND: df[(df["ahorro"] < 600) & (df["mes"] == "Enero")] -> vacío porque Enero tiene ahorro 800. Luego df con ahorro >= 800 y Enero -> 1 fila Enero 800.
- isin(): df[df["mes"].isin(["Enero", "Febrero", "Marzo"])] -> 3 filas.
- between(): df[df["ahorro"].between(700, 900)] -> 8 filas, fuera Mayo y Julio con 500.
- Filtro + columnas: between + [["mes", "ahorro"]] -> 8 filas, 2 columnas.
- Análisis final: df[df["ahorro"] == 900] [["mes", "ingresos", "gastos"]] -> Abril, Junio, Septiembre, Octubre.
Aprendizajes:
1. En & las dos condiciones deben cumplirse para el resultado.
2. isin() te ayuda a economizar código usando | o &.
3. Usando between obtengo rangos de resultados para una columna, y usando filtro + columnas quito las columnas con data innecesaria de mostrar.
## HORA 18 - 26/11/2026 - Financial Data Analyzer v1
- Entregable: notebooks/entregable_hora18.py
- Datos: 10 meses, 0 nulos, ahorro medio 760
- Mayor ahorro 900: Abril, Junio, Septiembre, Octubre. Menor 500: Mayo, Julio
- Revision IA: Acepte corregir idxmax() porque solo devolvia el primer maximo. Rechace dejar un solo mes como maximo porque ocultaba 3 meses iguales.
- 3 aprendizajes: 1) describe() resume en una tabla, 2) filtrar con df[df["ahorro"] > 700], 3) ordenar con sort_values(ascending=False)
## HORA 19 - 27/11/2026 - Sesión 1: Visualización y analizador financiero - Matplotlib: línea, barras, histograma. Aprendí a girar etiquetas, usar figsize y verificar el gráfico con el dato.
HORA 20 - Ejemplo guiado de visualizacion y analizador financiero
Cree la carpeta datasets y el archivo datasets/finanzas_mensuales.csv con 6 meses de ingresos y gastos.
Calcule la columna ahorro = ingresos - gastos con Pandas.
Lei el CSV con pd.read_csv y verifique la tabla.
Cree grafico de lineas de ingresos vs gastos con plt.plot y grafico de barras de ahorro con plt.bar.
Resultado: ingresos siempre por encima de gastos, ahorro de 700 en enero y febrero, y 800 de marzo a junio.
Aprendizajes: 1) En Jupyter no se usa Test-Path, se usa os.path.exists. 2) Pandas permite crear, calcular y guardar datos en CSV. 3) Matplotlib permite comparar con lineas y mostrar el resultado final con barras.
Hora 21: practica independiente de visualizacion financiera - carga de CSV con Pandas, calculo de totales y promedio, mes con mayor ahorro, grafico de lineas ingresos vs gastos, grafico de barras de ahorro y 3 conclusiones propias.
HORA 22 - Sesión 4: Aplicar visualización y analizador financiero a un pequeño problema o conjunto de datos
Archivo: notebooks/04_analizador_aplicado.ipynb

Se creó un pequeño conjunto de datos de Enero a Junio con Ingresos y Gastos, y se calculó Ahorro = Ingresos - Gastos.

Tabla: Enero 700, Febrero 800, Marzo 750, Abril 800, Mayo 800, Junio 800 de ahorro.

Analizador: mayor ahorro Febrero - 800 según código, menor ahorro Enero - 700, promedio de ahorro 775.0, promedio de ingresos 3550.0, promedio de gastos 2775.0.

Visualización: gráfico de líneas Ingresos vs Gastos y gráfico de barras de Ahorro por mes.

Conclusión 1: Mayor ahorro en Febrero, Abril, Mayo y Junio según gráfico, pero según el código sólo Febrero aparece con 800 porque idxmax devuelve el primer máximo. Menor ahorro en Enero con 700.

Conclusión 2: Ingresos y gastos tienen un desarrollo paralelo simétrico. Ingresos suben con pequeña baja en Marzo, gastos siguen el mismo movimiento con montos menores.

Conclusión 3: Ahorro estable entre 700 y 800. Sólo Enero y Marzo mostraron caída, la mayor parte de los meses están por encima.

Aprendizaje clave: idxmax devuelve el primer máximo cuando hay empates, por eso el gráfico es necesario para ver los cuatro meses con 800.

Estado: HORA 22 completada.
Hora 23: modularizacion y mejora del analizador financiero - funciones cargar_datos, calcular_totales, obtener_mejores_meses, obtener_peores_meses y mostrar_resultados. Se corrigio para que Mejor mes devuelva todos los meses con ahorro maximo y Peor mes todos con ahorro minimo. Resultados: ingresos 22100, gastos 17500, ahorro 4600. Mejor: Marzo, Abril, Mayo, Junio. Peor: Enero, Febrero.
Hora 24: Integración de modularización y visualización con Matplotlib - funciones cargar_datos, calcular_totales, obtener_mejores_meses, obtener_peores_meses, visualizar_ahorro, visualizar_finanzas y mostrar_resultados - gráfico de barras de ahorro y líneas de ingresos vs gastos vs ahorro - totales: ingresos 22100, gastos 17500, ahorro 4600 - dificultad: sangría dentro de funciones y editor trabado con Jupyter, se trabajó con archivo .py
HORA 25 - Sesión 1: Diseño de programas y notas breves

Nota 1. Diseñar un programa significa establecer el tema que deberá tratar el código, el objetivo que debe alcanzarse, establecer el formato del archivo a utilizar, identificar las bases de datos con las que se trabajarán (dataset) y establecer las tecnologías que se usarán para generar el código necesario.

Nota 2. En el caso de un analizador financiero: la primera tarea sería diseñar tema, objetivo, la base de datos y establecer las tecnologías a emplearse. La segunda tarea será importar las tecnologías a utilizarse, Python, pandas, matplotlib, numpy, etc. La tercera tarea será generar el código, dividido en cargar datos, calcular totales, buscar mejores y peores meses, y graficar. La cuarta tarea será enviar y guardar los resultados necesarios en los repositorios respectivos. La quinta tarea será redactar los informes necesarios de las actividades realizadas.

Nota 3. Entrada: los datos de un analizador financiero se ordenan en un dataset bien dimensionado, con meses, ingresos y gastos. Proceso: el programa los gestiona en las funciones respectivas que se establecen para generar la información y actividades buscadas, por ejemplo calcular totales, calcular ahorro y buscar mejores y peores meses. Salida: los resultados son la culminación de las funciones establecidas previamente, por ejemplo totales de ingresos, gastos y ahorro, tabla de mejores y peores meses, y gráficos de ingresos vs gastos y ahorro.

Nota 4. Funciones y responsabilidades. Cargar datos: lee el csv. Calcular totales: calcula totales de ingresos, gastos y ahorro. Buscar mejores y peores meses: encontrar los meses con mejor o peor ahorro. Graficar: se generan dos gráficos, barras de ahorro mensual y líneas de ingresos vs gastos.

Nota 5. Percibí que eran necesarios estos distintos archivos para sostener los avances que se iban obteniendo en el desarrollo del programa, el analizador financiero. Por ejemplo, modularizar los gráficos en la Hora 24 significó un avance en la complejidad del desarrollo de la completitud del programa. Además, al separar en funciones, una función como calcular totales o cargar datos se puede reutilizar en otro programa sin copiar todo el código.

Nota 6. La bitácora marca el rumbo de las actividades desarrolladas en el desarrollo de nuestro programa, en este caso un analizador financiero, y es un marcador de pautas seguro, establecido en la nube y/o los repositorios donde sean necesarios. Los notebooks señalan más sectorialmente cómo los distintos avances parciales del desarrollo van emergiendo. Y los entregables entonces significan ya los códigos finalmente establecidos para los fines del desarrollo de nuestro programa.
HORA 26 / 624 - Sesión 2 - Diseño de programas
Fecha: 2026-12-08
Tema: Continuar el diseño de programas. Analizador de gastos personales.
Problema: Identificar los principales ítems de gastos, cuánto suma cada ítem y cuánto suman en total.
Entradas: Nombre del ítem, precio por unidad, cantidad comprada por ítem por mes, totales por ítem en el total de meses.
Procesamiento: Sumar cantidad por ítem por mes. Multiplicar precio por cantidad para sacar gasto por ítem. Sumar gasto por mes durante todo el año.
Salidas: Nombres de ítems, gasto de cada ítem por mes, suma total por mes durante al menos un año. Enfoque cuantitativo, para pasar luego al cualitativo.
Módulos: 1. Registrar datos. 2. Calcular gasto por ítem. 3. Sumar por mes y total del año. 4. Mostrar tabla de 12 filas más fila final de total.
Dificultad: Me costó más el razonamiento que condujo a establecer los cuatro módulos generales.
Conclusiones: 1. Siempre tiendo a distinguir análisis cuantitativo de cualitativo. 2. Es mejor diseñar el marco lógico, analítico cuantitativo y cualitativo antes que la programación inmediata.
## HORA 27 / 624 - Sesión 3 - Descomposición funcional y planificación lógica

Fecha: 2026-12-08
Tema: Descomposición funcional, entradas, procesos, salidas y pseudocódigo. Continuación del diseño del analizador de gastos personales.

Conceptos estudiados:
1. Descomposición funcional: dividir un programa en operaciones o funciones independientes.
2. IPO (Input - Process - Output): identificar entradas, procesos y salidas.
3. Secuencia lógica: establecer el orden en que deben ejecutarse las operaciones.
4. Pseudocódigo: describir el funcionamiento de un programa mediante instrucciones sencillas, sin utilizar todavía Python.
5. Variable acumuladora: variable que almacena y actualiza progresivamente un resultado numérico.
6. Inicialización: establecer el valor inicial de una variable. El acumulador de gastos comienza en cero.

Ejercicios realizados:

1. Identifiqué las entradas para calcular el gasto de una compra: producto, precio unitario y cantidad.
2. Establecí el proceso: multiplicar precio unitario por cantidad para obtener el gasto individual.
3. Diferencié el gasto individual del gasto acumulado.
4. Elaboré la secuencia lógica: registrar datos, realizar operaciones parciales, calcular resultados totales y mostrar resultados.
5. Elaboré pseudocódigo para describir el funcionamiento general del analizador de gastos personales.
6. Practiqué el uso de un acumulador con tres productos: arroz (36 Bs.), leche (40 Bs.) y pan (20 Bs.). Gasto acumulado: 96 Bs.
7. Comprendí que el acumulador comienza en cero y aumenta progresivamente con cada gasto individual.

Mis 3 aprendizajes:
1. Aprendí a descomponer el funcionamiento de un programa en operaciones ordenadas y diferenciadas.
2. Aprendí a distinguir entre el cálculo individual de cada compra y la suma acumulada de todas las compras.
3. Aprendí el concepto de acumulador y la importancia de inicializarlo en cero.

Dificultad:
Al principio me costó comprender el concepto de acumulador, especialmente por qué debe comenzar en cero. Lo comprendí mediante un ejemplo de suma progresiva.

Resultado:
Se elaboró el pseudocódigo general del analizador de gastos personales, desde el registro de compras hasta la presentación de resultados.

Estado: HORA 27 COMPLETADA.