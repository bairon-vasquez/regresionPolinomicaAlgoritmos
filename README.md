📊 Análisis de Eficiencia de Algoritmos: Regresión Polinómica + IA (Gemini)
Este proyecto realiza un análisis empírico, matemático y asistido por Inteligencia Artificial sobre la eficiencia de múltiples algoritmos de ordenamiento clásicos (Bubble Sort, QuickSort, Counting Sort, MergeSort y TimSort).

El objetivo principal es comparar los tiempos de ejecución reales (empíricos) contra las predicciones teóricas. Para ello, utiliza un enfoque de dos capas:

Capa Matemática: Utiliza Regresión Polinómica para extraer la ecuación de rendimiento real (Ax² + Bx + C) basada en el hardware.

Capa de Inteligencia Artificial: Implementa el modelo Gemini de Google (LLM-as-a-judge) para analizar la ecuación con ruido generada por la PC y deducir la complejidad temporal teórica estricta (Big O), ignorando las latencias del procesador.

🚀 Características
Arquitectura Modular: Separación de procesos entre la generación de datos (laboratorio) y el análisis de datos (graficación e IA) para optimizar el tiempo de pruebas.

Medición de Alta Precisión: Uso de time.perf_counter() para capturar tiempos de ejecución exactos.

Análisis Matemático: Cálculo de coeficientes mediante Regresión Polinómica con numpy.

Integración con IA Generativa: Uso de la API de Google Gemini mediante Few-Shot Prompting para clasificación automatizada.

Visualización: Gráficas comparativas generadas con matplotlib que contrastan la curva matemática con el veredicto de la IA.

📋 Requisitos Previos
Para ejecutar este proyecto necesitas tener instalado:

Python 3.8 o superior.

Una API Key gratuita de Google AI Studio (necesaria para el análisis inteligente).

Las siguientes librerías de Python:

pandas

numpy

matplotlib

openpyxl

google-genai (o google-generativeai)

🛠️ Instalación y Configuración
1. Clonar el repositorio:

Bash
git clone https://github.com/bairon-vasquez/regresionPolinomicaAlgoritmos.git
cd regresionPolinomicaAlgoritmos
2. Instalar las dependencias:

Bash
pip install pandas numpy matplotlib openpyxl google-genai google-generativeai
3. Configurar la API Key:
Abre el script de análisis (ej. 2_analizar_con_ia.py) y reemplaza la variable MI_API_KEY con tu clave real obtenida de Google AI Studio.

⚠️ ¡Importante: Nunca subas tu API Key directamente a GitHub!

▶️ Uso
El flujo de trabajo está dividido en dos pasos:

Paso 1: Generar los Datos Empíricos
Ejecuta el script de generación para correr los algoritmos, medir los tiempos y crear el archivo tiempos_ordenamiento.xlsx.

Bash
python 1_generar_datos.py
Paso 2: Análisis Híbrido y Graficación
Ejecuta el script de análisis. Este leerá el Excel, calculará las ecuaciones, consultará a Gemini y mostrará la gráfica final.

Bash
python 2_analizar_con_ia.py
🔧 Solución de Problemas (Troubleshooting)
Error 404 Model not found: Si la API de Google rechaza la conexión indicando que el modelo no existe, ejecuta el script listar_modelos.py incluido en este repositorio. Esto imprimirá los modelos de Gemini activos en tu región para que actualices el nombre en el código principal.

Error API_KEY_INVALID: Verifica que tu clave esté entre comillas en el código y no tenga espacios en blanco accidentales.