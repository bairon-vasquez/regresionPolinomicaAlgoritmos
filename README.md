# 📊 Análisis de Eficiencia de Algoritmos con Regresión Polinómica

Este proyecto realiza un análisis empírico y matemático de la eficiencia de tres algoritmos de ordenamiento clásicos: **Bubble Sort**, **QuickSort** y **Counting Sort**.

El objetivo principal es comparar los tiempos de ejecución reales (Empíricos) contra las predicciones teóricas utilizando **Regresión Polinómica** para determinar la curva de complejidad temporal ($O(n)$) de cada algoritmo.

## 🚀 Características

* **Implementación de Algoritmos:** Código limpio de Bubble Sort, QuickSort y Counting Sort.
* **Medición de Alta Precisión:** Uso de `time.perf_counter()` para capturar tiempos de ejecución exactos.
* **Análisis Matemático:** Cálculo de coeficientes mediante **Regresión Polinómica** (con `numpy`) para obtener la ecuación de la curva de tiempo ($Ax^2 + Bx + C$).
* **Exportación de Datos:** Generación automática de un archivo Excel (`.xlsx`) con tablas comparativas.
* **Visualización:** Gráficas comparativas generadas con `matplotlib`.

## 📋 Requisitos Previos

Para ejecutar este proyecto necesitas tener instalado:

* **Python 3.8** o superior.
* Las siguientes librerías de Python:
    * `pandas` (Manejo de datos y DataFrames)
    * `numpy` (Cálculo matemático y regresión)
    * `matplotlib` (Generación de gráficas)
    * `openpyxl` (Motor para escribir archivos Excel)

## 🛠️ Instalación y Configuración

Sigue estos pasos para ejecutar el proyecto en tu máquina local:

1.  **Clonar el repositorio:**
    ```bash
    git clone https://github.com/bairon-vasquez/regresionPolinomicaAlgoritmos.git
    cd regresionPolinomicaAlgoritmos
    ```

2.  **Instalar las dependencias:**
    Puedes instalar todas las librerías necesarias con el siguiente comando:

    ```bash
    pip install pandas numpy matplotlib openpyxl
    ```

    *O si el repositorio incluye un archivo requirements.txt:*
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ Uso

Simplemente ejecuta el script principal (asegúrate de estar en la carpeta del proyecto):

```bash
python nombre_de_tu_script.py