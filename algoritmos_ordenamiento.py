import time
import random
import pandas as pd
import sys

# Aumentamos el límite de recursión para Quicksort en listas grandes
sys.setrecursionlimit(20000)

# --- 1. DEFINICIÓN DE LOS ALGORITMOS ---

def bubble_sort(arr):
    n = len(arr)
    # Hacemos una copia para no ordenar el arreglo original y afectar a los otros tests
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
    # Encontrar el máximo para saber el rango
    max_val = max(arr)
    count = [0] * (max_val + 1)
    
    for num in arr:
        count[num] += 1
    
    arr_ordenado = []
    for i, c in enumerate(count):
        arr_ordenado.extend([i] * c)
    return arr_ordenado

# --- 2. CONFIGURACIÓN DEL EXPERIMENTO ---

tamanos_arreglo = [10, 100, 1000, 10000,100000]  # Puedes ajustar estos tamaños según tu necesidad
resultados = []

print("Iniciando análisis de tiempos... (Esto puede tardar unos segundos)")

for n in tamanos_arreglo:
    print(f"Procesando arreglos de tamaño: {n}")
    
    # Generamos un arreglo aleatorio de tamaño n con números entre 0 y n
    datos_base = [random.randint(0, n) for _ in range(n)]
    
    # -- Medición Burbuja --
    inicio = time.perf_counter() # Usamos perf_counter para alta precisión
    bubble_sort(datos_base)
    fin = time.perf_counter()
    resultados.append({
        "Algoritmo": "Burbuja",
        "Tamaño (n)": n,
        "Tiempo (segundos)": fin - inicio
    })
    
    # -- Medición Quicksort --
    inicio = time.perf_counter()
    quicksort(datos_base)
    fin = time.perf_counter()
    resultados.append({
        "Algoritmo": "Quicksort",
        "Tamaño (n)": n,
        "Tiempo (segundos)": fin - inicio
    })
    
    # -- Medición Counting Sort --
    inicio = time.perf_counter()
    counting_sort(datos_base)
    fin = time.perf_counter()
    resultados.append({
        "Algoritmo": "CountingSort",
        "Tamaño (n)": n,
        "Tiempo (segundos)": fin - inicio
    })

# --- 3. EXPORTAR A EXCEL ---

df = pd.DataFrame(resultados)

# Mostramos la tabla en consola para verificar
print("\n--- TABLA DE RESULTADOS ---")
print(df)

# Guardamos en Excel
nombre_archivo = "tiempos_ordenamiento.xlsx"
df.to_excel(nombre_archivo, index=False)
print(f"\nArchivo '{nombre_archivo}' generado exitosamente.")