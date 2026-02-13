import time
import random
import pandas as pd
import sys
import numpy as np  # Librería nueva para la matemática

# Aumentamos límite de recursión para Quicksort
sys.setrecursionlimit(20000)

# --- 1. DEFINICIÓN DE LOS ALGORITMOS ---
def bubble_sort(arr):
    n = len(arr)
    arr_copia = arr.copy()
    for i in range(n):
        for j in range(0, n-i-1):
            if arr_copia[j] > arr_copia[j+1]:
                arr_copia[j], arr_copia[j+1] = arr_copia[j+1], arr_copia[j]
    return arr_copia

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivote = arr[len(arr) // 2]
    izquierda = [x for x in arr if x < pivote]
    medio = [x for x in arr if x == pivote]
    derecha = [x for x in arr if x > pivote]
    return quicksort(izquierda) + medio + quicksort(derecha)

def counting_sort(arr):
    if not arr:
        return arr
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for num in arr:
        count[num] += 1
    arr_ordenado = []
    for i, c in enumerate(count):
        arr_ordenado.extend([i] * c)
    return arr_ordenado

# --- 2. RECOLECCIÓN DE DATOS ---
tamanos = [10, 100, 1000, 10000] 
datos_completos = []

print("Iniciando experimentos y regresión matemática...")

for n in tamanos:
    datos_base = [random.randint(0, n) for _ in range(n)]
    
    # Burbuja
    inicio = time.perf_counter()
    bubble_sort(datos_base)
    tiempo = time.perf_counter() - inicio
    datos_completos.append({"Algoritmo": "Burbuja", "N": n, "Tiempo_Real": tiempo})

    # Quicksort
    inicio = time.perf_counter()
    quicksort(datos_base)
    tiempo = time.perf_counter() - inicio
    datos_completos.append({"Algoritmo": "Quicksort", "N": n, "Tiempo_Real": tiempo})

    # Counting
    inicio = time.perf_counter()
    counting_sort(datos_base)
    tiempo = time.perf_counter() - inicio
    datos_completos.append({"Algoritmo": "CountingSort", "N": n, "Tiempo_Real": tiempo})

# --- 3. PROCESAMIENTO MATEMÁTICO Y EXCEL ---

df = pd.DataFrame(datos_completos)
nombre_archivo = "Analisis_Algoritmos_Regresion.xlsx"

# Usamos ExcelWriter para escribir múltiples tablas en la misma hoja
with pd.ExcelWriter(nombre_archivo, engine='openpyxl') as writer:
    
    fila_actual = 0 # Controla en qué fila de Excel escribimos
    
    for algoritmo in ["Burbuja", "Quicksort", "CountingSort"]:
        # Filtramos los datos solo de este algoritmo
        df_algo = df[df["Algoritmo"] == algoritmo].copy()
        
        # --- AQUÍ OCURRE LA REGRESIÓN POLINÓMICA ---
        x = df_algo["N"]
        y = df_algo["Tiempo_Real"]
        
        # Grado del polinomio: 
        # Usamos grado 2 (Cuadrático) para Burbuja porque es O(n^2)
        # Usamos grado 1 (Lineal) para Counting porque es O(n)
        grado = 2 if algoritmo == "Burbuja" else 1 
        if algoritmo == "Quicksort": grado = 2 # Aproximación cuadrática para visualizar
        
        # np.polyfit devuelve los coeficientes del polinomio (ax^2 + bx + c)
        coeficientes = np.polyfit(x, y, grado) 
        polinomio = np.poly1d(coeficientes) # Crea la función matemática
        
        # Calculamos el tiempo que la fórmula predice
        df_algo["Tiempo_Estimado_Regresion"] = polinomio(x)
        
        # Formateamos ecuación para mostrarla como texto
        ecuacion_texto = f"Ecuación: {polinomio}"
        
        # --- ESCRITURA EN EXCEL ---
        # 1. Escribir el nombre del algoritmo y la ecuación encontrada
        pd.DataFrame([f"ALGORITMO: {algoritmo}", ecuacion_texto]).to_excel(
            writer, sheet_name="Resultados", startrow=fila_actual, startcol=0, index=False, header=False
        )
        fila_actual += 2
        
        # 2. Escribir la tabla de datos
        df_algo[["N", "Tiempo_Real", "Tiempo_Estimado_Regresion"]].to_excel(
            writer, sheet_name="Resultados", startrow=fila_actual, startcol=0, index=False
        )
        
        # Dejar espacio para la siguiente tabla
        fila_actual += len(df_algo) + 3

print(f"Análisis completado. Archivo '{nombre_archivo}' creado.")
print("Ahora el Excel contiene los tiempos reales Y los calculados por regresión.")