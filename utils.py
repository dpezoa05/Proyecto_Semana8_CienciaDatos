# MÓDULO DE UTILIDADES Y CALIDAD DE DATOS 
import pandas as pd
import numpy as np

def evaluar_calidad_datos(ruta_csv):
    """
    Realiza un diagnóstico profundo de la calidad del dataset
    utilizando estructuras vectorizadas de NumPy y Pandas,
    limpiando y forzando el tipado numérico de forma estricta.
    """
    df = pd.read_csv(ruta_csv)
    
    print(f"DIMENSIONES DETECTADAS: {df.shape[0]} registros y {df.shape[1]} variables.\n")
    
    nulos = df.isnull().sum()
    print("VALORES NULOS DETECTADOS POR COLUMNA:")
    print(nulos[nulos > 0] if nulos.sum() > 0 else "No se detectaron valores nulos estructurales.\n")
    
    duplicados = df.duplicated().sum()
    print(f"REGISTROS DUPLICADOS: {duplicados} filas idénticas detectadas.\n")
    
    columnas_numericas = ['caudal_entrada_m3_d', 'DBO_entrada_mg_L', 'SST_entrada_mg_L', 
                          'pH_entrada', 'energia_aeracion_kWh', 'lodos_generados_kg_d', 'DBO_salida_mg_L']
    
    for col in columnas_numericas:
        if col in df.columns:

            df[col] = df[col].astype(str).str.strip().str.replace(',', '.', regex=False)
            df[col] = pd.to_numeric(df[col], errors='coerce')
    

    ph_array = df['pH_entrada'].to_numpy()
    caudal_array = df['caudal_entrada_m3_d'].to_numpy()
    
    ph_invalidos = np.sum((ph_array < 0) | (ph_array > 14))
    caudal_negativo = np.sum(caudal_array < 0)
    
    print(f"INCONSISTENCIAS DE pH (Fuera de rango 0-14): {ph_invalidos} registros.")
    print(f"INCONSISTENCIAS DE CAUDAL (Valores negativos): {caudal_negativo} registros.")
   
    
    return df

if __name__ == "__main__":
    evaluar_calidad_datos('dataset_set_A_aguas_residuales.xlsx - Sheet1.csv')