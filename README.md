# 📊 Análisis de Eficiencia de Algoritmos: Regresión Polinómica + IA (Gemini)

Este proyecto realiza un análisis empírico, matemático y asistido por Inteligencia Artificial sobre la eficiencia de múltiples algoritmos de ordenamiento clásicos (Bubble Sort, QuickSort, Counting Sort, MergeSort y TimSort).

El objetivo principal es comparar los tiempos de ejecución reales (empíricos) contra las predicciones teóricas. Para ello, utiliza un enfoque de dos capas:

1. **Capa Matemática:** Utiliza **Regresión Polinómica** para extraer la ecuación de rendimiento real (Ax² + Bx + C) basada en el hardware.
2. **Capa de Inteligencia Artificial:** Implementa el modelo **Gemini de Google** (LLM-as-a-judge) para analizar la ecuación con ruido generada por la PC y deducir la complejidad temporal teórica estricta (Big O), ignorando las latencias del procesador.

---

## 🚀 Características

- **Arquitectura Modular:** Separación de procesos entre la generación de datos (laboratorio) y el análisis de datos (graficación e IA) para optimizar el tiempo de pruebas.
- **Medición de Alta Precisión:** Uso de `time.perf_counter()` para capturar tiempos de ejecución exactos.
- **Análisis Matemático:** Cálculo de coeficientes mediante Regresión Polinómica con `numpy`.
- **Integración con IA Generativa:** Uso de la API de Google Gemini mediante *Few-Shot Prompting* para clasificación automatizada.
- **Visualización:** Gráficas comparativas generadas con `matplotlib` que contrastan la curva matemática con el veredicto de la IA.

---

## 📋 Requisitos Previos

Para ejecutar este proyecto necesitas tener instalado:

- **Python 3.8** o superior.
- Una **API Key gratuita de Google AI Studio** (necesaria para el análisis inteligente).
- Las siguientes librerías de Python:
  - `pandas`
  - `numpy`
  - `matplotlib`
  - `openpyxl`
  - `google-genai` (o `google-generativeai`)

---

## 🛠️ Instalación y Configuración

### 1. Clonar el repositorio

```bash
git clone https://github.com/bairon-vasquez/regresionPolinomicaAlgoritmos.git
cd regresionPolinomicaAlgoritmos
```

### 2. Instalar las dependencias

```bash
pip install pandas numpy matplotlib openpyxl google-genai google-generativeai python-dotenv
```

### 3. Configurar la API Key

Crea un archivo llamado `.env` en la raíz del proyecto y agrega tu clave de la siguiente manera:

```env
API_KEY_GOOGLE=TU_API_KEY_AQUI
```

> ⚠️ **¡Importante!** Asegúrate de tener un archivo `.gitignore` que incluya `.env` para no subir tu clave a GitHub.

---

## ▶️ Uso

El flujo de trabajo está dividido en dos pasos para no sobrecargar tu procesador:

### Paso 1: Generar los Datos Empíricos

Ejecuta el script de generación para correr los algoritmos, medir los tiempos y crear el archivo `tiempos_ordenamiento.xlsx`.

```bash
python algoritmos_ordenamiento.py
```

### Paso 2: Análisis Híbrido y Graficación

Ejecuta el script de análisis. Este leerá el Excel, calculará las ecuaciones, consultará a Gemini y mostrará la gráfica final.

```bash
python Grafica_Regresion.py
```

---

## 📁 Estructura del Proyecto

```
regresionPolinomicaAlgoritmos/
│
├── algoritmos_ordenamiento.py  # Script de laboratorio: ejecuta y mide los algoritmos
├── Grafica_Regresion.py        # Script de análisis: regresión + consulta a Gemini + gráfica
├── listar_modelos.py           # Utilidad para ver los modelos de Gemini disponibles en tu región
├── tiempos_ordenamiento.xlsx   # (generado) Resultados empíricos de los algoritmos
├── .env                        # (local) Archivo con tu API Key — NO subir a GitHub
├── .gitignore
└── README.md
```

---

## 📊 ¿Cómo Funciona?

```
Datos de entrada (arrays de distintos tamaños)
        ↓
algoritmos_ordenamiento.py
  → Ejecuta: BubbleSort, QuickSort, CountingSort, MergeSort, TimSort
  → Mide tiempos con time.perf_counter()
  → Guarda resultados en tiempos_ordenamiento.xlsx
        ↓
Grafica_Regresion.py
  → Lee el Excel con pandas
  → Aplica Regresión Polinómica (numpy) → obtiene ecuación Ax² + Bx + C
  → Envía la ecuación a Gemini (Few-Shot Prompting)
  → Gemini deduce la complejidad Big O teórica
  → matplotlib grafica: curva real vs. predicción de la IA
```

---

## 🔧 Solución de Problemas (Troubleshooting)

**Error `404 Model not found`**
Si la API de Google rechaza la conexión indicando que el modelo no existe, ejecuta el script `listar_modelos.py` incluido en este repositorio para ver los modelos de Gemini activos en tu región y actualiza el nombre en el código principal.

**Error `API_KEY_INVALID`**
Verifica que tu clave en el archivo `.env` esté correcta y no tenga espacios en blanco accidentales.

**El archivo `.xlsx` no se genera**
Asegúrate de haber ejecutado primero `algoritmos_ordenamiento.py` antes de correr el script de análisis.

---

## 🧠 Tecnologías Utilizadas

| Tecnología | Uso |
|---|---|
| Python 3.8+ | Lenguaje principal |
| NumPy | Regresión polinómica |
| Pandas | Lectura/escritura del Excel |
| Matplotlib | Visualización de gráficas |
| Google Gemini API | Análisis inteligente (LLM-as-a-judge) |
| python-dotenv | Manejo seguro de la API Key |

---

## 📄 Licencia

Este proyecto está bajo la licencia MIT. Consulta el archivo `LICENSE` para más detalles.

---

## 👤 Autor

**Bairon Vasquez**
- GitHub: [@bairon-vasquez](https://github.com/bairon-vasquez)