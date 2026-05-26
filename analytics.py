
# MÓDULO DE ANÁLISIS ESTADÍSTICO Y GRAFICACIÓN 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import scipy.stats as stats
from utils import evaluar_calidad_datos

def ejecutar_analisis_estadistico(df):
    """
    Realiza un contraste de hipótesis distribucional utilizando SciPy
    para evaluar diferencias significativas de caudal entre plantas.
    """
    print("\n=== ANALÍTICA AVANZADA CON SCIPY ===")
    caudal_norte = df[df['planta'] == 'Planta Norte']['caudal_entrada_m3_d']
    caudal_centro = df[df['planta'] == 'Planta Centro']['caudal_entrada_m3_d']
    caudal_sur = df[df['planta'] == 'Planta Sur']['caudal_entrada_m3_d']  

    _, p_norm = stats.shapiro(df['caudal_entrada_m3_d'])
    print(f" Prueba de Normalidad (Shapiro-Wilk) p-valor: {p_norm:.4e}")  
    stat, p_val = stats.kruskal(caudal_norte, caudal_centro, caudal_sur)
    print(f" Prueba No Paramétrica de Kruskal-Wallis entre Plantas:")
    print(f"   - Estadístico de prueba (H): {stat:.4f}")
    print(f"   - p-valor resultante: {p_val:.4e}")
    
    if p_val < 0.05:
        print("   - Conclusión: Existe una diferencia estadísticamente significativa en los caudales entre las plantas (p < 0.05).")
    else:
        print("   - Conclusión: No existen diferencias estadísticas significativas en los caudales entre las plantas (p >= 0.05).")
    print("====================================")

def generar_dashboard_visual(df):
    """
    Genera componentes de visualización avanzada combinando la precisión
    de Seaborn y la interactividad dinámica de Plotly Express.
    """
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        data=df,
        x='DBO_entrada_mg_L',
        y='DBO_salida_mg_L',
        hue='planta',
        style='cumplimiento_norma',
        palette='Set2',
        s=100
    )
    plt.title('Análisis de Carga Orgánica: DBO Entrada vs DBO Salida por Planta', fontsize=14, pad=15)
    plt.xlabel('DBO Entrada (mg/L)', fontsize=12)
    plt.ylabel('DBO Salida (mg/L)', fontsize=12)
    plt.axhline(y=35, color='red', linestyle='--', alpha=0.7, label='Límite Normativo Máximo (35 mg/L)')
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.tight_layout()
    print("\n Desplegando gráfico estático de Seaborn... (Cierra la ventana del gráfico para continuar)")
    plt.show()
    print(" Abriendo dashboard interactivo de Plotly en el navegador...")
    fig = px.scatter(
        df,
        x='energia_aeracion_kWh',
        y='lodos_generados_kg_d',
        color='planta',
        size='caudal_entrada_m3_d',
        hover_data=['pH_entrada', 'DBO_salida_mg_L'],
        title='Dashboard Interactivo: Eficiencia Energética y Generación de Biosólidos',
        labels={
            'energia_aeracion_kWh': 'Energía de Aeración (kWh)',
            'lodos_generados_kg_d': 'Lodos Generados (kg/d)',
            'planta': 'Unidad Operativa'
        }
    )
    fig.update_layout(margin=dict(l=40, r=40, t=60, b=40))
    fig.show()
if __name__ == "__main__":
    ruta_datos = 'dataset_set_A_aguas_residuales.xlsx - Sheet1.csv'
    df_limpio = evaluar_calidad_datos(ruta_datos)
    ejecutar_analisis_estadistico(df_limpio)
    generar_dashboard_visual(df_limpio)