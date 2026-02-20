import google.generativeai as genai

# Pon tu API Key aquí
MI_API_KEY = "AIzaSyAj_Y_IybBJAQ11qGNPTfiBJmvlnzfODoo"
genai.configure(api_key=MI_API_KEY)

print("Buscando modelos disponibles en los servidores de Google...\n")

try:
    # Preguntamos por todos los modelos que soportan generación de texto
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"✅ Modelo disponible: {m.name}")
            
    print("\n¡Copia uno de los nombres de arriba (ej. 'models/gemini-1.5-flash')!")
except Exception as e:
    print(f"Error al buscar modelos: {e}")