import pandas as pd
from langdetect import detect
from deep_translator import GoogleTranslator
import re

def es_texto_en_ingles(texto):
    try:
        return detect(texto) == 'en'
    except:
        return False

def limpiar_texto(texto):
    texto = str(texto).strip()
    texto = re.sub(r'\s+', ' ', texto)
    return texto

def main():
    ruta_excel = r"C:\Users\mxm117780\Desktop\gallo.xlsx"

    # Leer todas las hojas del Excel
    hojas = pd.read_excel(ruta_excel, sheet_name=None)

    traductor = GoogleTranslator(source='en', target='es')
    encontrados = {}

    for nombre_hoja, datos in hojas.items():
        print("Procesando hoja:", nombre_hoja)
        for columna in datos.columns:
            for valor in datos[columna]:
                
                if pd.isna(valor):
                    continue
                print("Procesando hoja:", valor)
                texto = limpiar_texto(valor)

                if len(texto) < 2:
                    continue
#es_texto_en_ingles(texto)
                if  texto not in encontrados:
                    try:
                        traduccion = traductor.translate(texto)
                        encontrados[texto] = traduccion
                    except:
                        encontrados[texto] = "Error al traducir"

    # Crear Excel de salida
    resultado_df = pd.DataFrame(
        encontrados.items(),
        columns=["Texto en inglés", "Traducción al español"]
    )

    resultado_df.to_excel("palabras_ingles_traducidas.xlsx", index=False)
    print("✅ Archivo 'palabras_ingles_traducidas.xlsx' creado correctamente.")

if __name__ == "__main__":
    main()