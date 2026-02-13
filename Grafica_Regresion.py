import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Cargar los datos del archivo subido
# Nota: Pandas detectará automáticamente si es csv o xlsx, 
# ajusta el nombre si es necesario. Basado en tu subida:
archivo = 'tiempos_ordenamiento.xlsx' 
try:
    df = pd.read_excel(archivo)
except:
    # Si dio error, intentamos leerlo como csv (por si acaso el formato cambió)
    df = pd.read_csv('tiempos_ordenamiento.xlsx - Sheet1.csv')

# 2. Configurar la gráfica
plt.figure(figsize=(10, 6))
colores = {'Burbuja': 'red', 'Quicksort': 'blue', 'CountingSort': 'green'}
estilos = {'Burbuja': '-', 'Quicksort': '--', 'CountingSort': '-.'}

# 3. Iterar por cada algoritmo para calcular su regresión y graficar
for algoritmo in df['Algoritmo'].unique():
    datos = df[df['Algoritmo'] == algoritmo]
    x = datos['Tamaño (n)'].values
    y = datos['Tiempo (segundos)'].values
    
    # --- REGRESIÓN POLINÓMICA ---
    # Burbuja es cuadrático (grado 2), los otros son muy rápidos (usaremos grado 2 para ajustar la curva)
    grado = 2 
    coeficientes = np.polyfit(x, y, grado)
    polinomio = np.poly1d(coeficientes)
    
    # Generar puntos para una línea suave (desde 0 hasta el máximo N)
    x_linea = np.linspace(0, max(x), 100)
    y_linea = polinomio(x_linea)
    
    # Graficar los Puntos Reales (Scatter)
    plt.scatter(x, y, color=colores.get(algoritmo, 'black'), s=50, label=f'{algoritmo} (Datos)')
    
    # Graficar la Curva de Regresión
    plt.plot(x_linea, y_linea, color=colores.get(algoritmo, 'black'), 
             linestyle=estilos.get(algoritmo, '-'), linewidth=2, 
             label=f'{algoritmo} (Regresión)')

    # Mostrar la ecuación en consola
    print(f"Ecuación {algoritmo}: {polinomio}")

# 4. Detalles estéticos de la gráfica
plt.title('Análisis de Eficiencia: Tamaño del Arreglo vs Tiempo (Regresión Polinómica)', fontsize=14)
plt.xlabel('Tamaño del Arreglo (n)', fontsize=12)
plt.ylabel('Tiempo (segundos)', fontsize=12)
plt.legend()
plt.grid(True, linestyle='--', alpha=0.7)

# Mostrar gráfica
plt.tight_layout()
plt.show()