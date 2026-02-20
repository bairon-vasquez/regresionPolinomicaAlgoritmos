import os
from google import genai
from dotenv import load_dotenv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import time

# 1. Cargar las variables ocultas del archivo .env
load_dotenv()
MI_API_KEY = os.getenv("API_KEY_GOOGLE")

# 1. La nueva forma de conectarse
cliente_ia = genai.Client(api_key=MI_API_KEY) 

def consultar_big_o_ia(ecuacion, algoritmo):
    prompt = f"""
    Eres un evaluador matemático estricto. Analiza esta ecuación polinómica extraída 
    del rendimiento empírico de un algoritmo en una PC. Tu único objetivo es determinar 
    su Complejidad Temporal Teórica (Big O).
    
    Regla de Oro: En el mundo real, la PC genera 'ruido'. Si el coeficiente de n² es 
    absurdamente pequeño (ej. menor a 1e-08), considéralo ruido del sistema y clasifícalo 
    como O(n log n) o O(n).
    
    Ejemplo 1: T(n) = 1.23e-11 n² + 4.56e-06 n + 0.00 -> Responde: O(n log n)
    Ejemplo 2: T(n) = 2.48e-08 n² + 1.25e-06 n + 0.05 -> Responde: O(n²)
    Ejemplo 3: T(n) = 5.12e-13 n² + 1.05e-07 n + 0.01 -> Responde: O(n)
    
    Ecuación a evaluar: {ecuacion}
    Algoritmo: {algoritmo}
    
    Responde ÚNICA Y EXCLUSIVAMENTE con la notación Big O, sin texto adicional.
    """
    try:
        # 2. La nueva forma de pedir respuestas
        respuesta = cliente_ia.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        return respuesta.text.strip()
    except Exception as e:
        print(f"\n[ALERTA] Error IA: {e}\n")
        return "Error de Conexión IA"

if __name__ == "__main__":
    print("Iniciando análisis híbrido (Matemáticas Locales + IA en la Nube)...")
    
    # Intentamos leer Excel, si falla intentamos con CSV basado en tus archivos
    try:
        df = pd.read_excel('tiempos_ordenamiento.xlsx')
    except:
        df = pd.read_csv('tiempos_ordenamiento.xlsx - Sheet1.csv')
    
    plt.figure(figsize=(14, 8))
    colores = {'Quicksort': '#1f77b4', 'CountingSort': '#2ca02c', 'MergeSort': '#9467bd', 'TimSort': '#ff7f0e', 'Burbuja': '#d62728'}
    estilos = {'Quicksort': '--', 'CountingSort': '-.', 'MergeSort': ':', 'TimSort': '-', 'Burbuja': '-'}

    print("\n--- RESULTADOS DEL ANÁLISIS ---")

    for algoritmo in df['Algoritmo'].unique():
        datos = df[df['Algoritmo'] == algoritmo]
        x = datos['Tamaño (n)'].values
        y = datos['Tiempo (segundos)'].values
        
        if len(x) < 3:
            continue # Necesitamos al menos 3 puntos para una curva de grado 2
            
        # 1. Tu PC calcula la ecuación exacta
        coef_pc = np.polyfit(x, y, 2)
        ecuacion_pc = f"T(n) = {coef_pc[0]:.4e}n² + {coef_pc[1]:.4e}n + {coef_pc[2]:.4e}"
        
        # 2. Consultamos a la IA (con un pequeño delay para no saturar la API gratuita)
        print(f"Enviando ecuación de {algoritmo} a la IA...")
        veredicto_ia = consultar_big_o_ia(ecuacion_pc, algoritmo)
        time.sleep(1) # Pausa de 1 segundo entre algoritmos
        
        print(f"[{algoritmo}]")
        print(f"  Ecuación PC: {ecuacion_pc}")
        print(f"  Veredicto IA: {veredicto_ia}\n")
        
        # 3. Preparar los datos visuales
        poly = np.poly1d(coef_pc)
        x_linea = np.linspace(0, max(x), 100)
        y_linea = poly(x_linea)
        
        plt.scatter(x, y, color=colores.get(algoritmo, 'black'), s=60)
        
        # Combinamos todo en la leyenda de la gráfica
        label_texto = f"{algoritmo} | IA: {veredicto_ia} | {ecuacion_pc}"
        plt.plot(x_linea, y_linea, color=colores.get(algoritmo, 'black'), 
                 linestyle=estilos.get(algoritmo, '-'), linewidth=2.5, label=label_texto)

    # Detalles de la gráfica
    plt.title('Análisis de Algoritmos: Ecuación PC + Veredicto de Inteligencia Artificial', fontsize=15)
    plt.xlabel('Tamaño del Arreglo (N)', fontsize=12)
    plt.ylabel('Tiempo (Segundos)', fontsize=12)
    plt.legend(loc='upper left', fontsize=10, shadow=True, title="Algoritmo | Deducción IA | Ecuación del PC")
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    
    print("Desplegando gráfica...")
    plt.show()