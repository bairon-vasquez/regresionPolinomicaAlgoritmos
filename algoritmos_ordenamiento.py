import time
import random
import pandas as pd
import sys

# Aumentamos límite de recursión para Quicksort
sys.setrecursionlimit(200000)

# --- ALGORITMOS ---
def quicksort(arr):
    if len(arr) <= 1: return arr
    pivote = arr[len(arr) // 2]
    izquierda = [x for x in arr if x < pivote]
    medio = [x for x in arr if x == pivote]
    derecha = [x for x in arr if x > pivote]
    return quicksort(izquierda) + medio + quicksort(derecha)

def counting_sort(arr):
    if not arr: return arr
    max_val = max(arr)
    count = [0] * (max_val + 1)
    for num in arr: count[num] += 1
    arr_ordenado = []
    for i, c in enumerate(count): arr_ordenado.extend([i] * c)
    return arr_ordenado

def merge_sort(arr):
    if len(arr) <= 1: return arr
    medio = len(arr) // 2
    izq = merge_sort(arr[:medio])
    der = merge_sort(arr[medio:])
    resultado = []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] < der[j]:
            resultado.append(izq[i])
            i += 1
        else:
            resultado.append(der[j])
            j += 1
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado

def tim_sort(arr):
    return sorted(arr)

# --- EXPERIMENTO ---
if __name__ == "__main__":
    tamanos = [1000, 5000, 10000, 25000, 50000, 75000, 100000]
    resultados = []
    
    print(f"Ejecutando pruebas para los tamaños: {tamanos}...")
    
    algoritmos = {
        "Quicksort": quicksort,
        "CountingSort": counting_sort,
        "MergeSort": merge_sort,
        "TimSort": tim_sort
    }
    
    for n in tamanos:
        datos_base = [random.randint(0, n) for _ in range(n)]
        for nombre, funcion in algoritmos.items():
            inicio = time.perf_counter()
            funcion(datos_base)
            fin = time.perf_counter()
            resultados.append({"Algoritmo": nombre, "Tamaño (n)": n, "Tiempo (segundos)": fin - inicio})

    # Guardar en Excel
    df = pd.DataFrame(resultados)
    df.to_excel("tiempos_ordenamiento.xlsx", index=False)
    print("✓ Experimento finalizado. Datos guardados en 'tiempos_ordenamiento.xlsx'.")