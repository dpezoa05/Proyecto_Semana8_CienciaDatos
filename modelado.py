# MÓDULO DE ENTRENAMIENTO, VALIDACIÓN CRUZADA Y PERSISTENCIA 
import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split, cross_val_score, KFold
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import classification_report, accuracy_score, confusion_matrix
from utils import evaluar_calidad_datos

def ejecutar_pipeline_machine_learning(df):
    """
    Ejecuta el flujo completo de ciencia de datos: división de muestras,
    entrenamiento de un Árbol de Decisión, evaluación en test,
    validación cruzada estricta para medir sobreajuste y persistencia con Joblib.
    """
    print("\n=== FLUJO DE TRABAJO EN MACHINE LEARNING ===")
    caracteristicas = ['caudal_entrada_m3_d', 'DBO_entrada_mg_L', 'SST_entrada_mg_L', 
                        'pH_entrada', 'energia_aeracion_kWh', 'lodos_generados_kg_d']
    X = df[caracteristicas]
    y = df['cumplimiento_norma']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"Tamaño de la muestra de Entrenamiento: {X_train.shape[0]} registros.")
    print(f"Tamaño de la muestra de Prueba (Test): {X_test.shape[0]} registros.\n")
    modelo = DecisionTreeClassifier(max_depth=5, random_state=42)
    modelo.fit(X_train, y_train)
    print("Modelo de Árbol de Decision exitoso\n")
    y_pred = modelo.predict(X_test)
    accuracy_test = accuracy_score(y_test, y_pred)
    print("REPORTE DE CLASIFICACIÓN (Muestra de Prueba):")
    print(classification_report(y_test, y_pred))
    print("MATRIZ DE CONFUSIÓN:")
    print(confusion_matrix(y_test, y_pred))
    print("")
    kfold = KFold(n_splits=5, shuffle=True, random_state=42)
    metricas_cv = cross_val_score(modelo, X, y, cv=kfold, scoring='accuracy')
    print("RESULTADOS DE LA VALIDACIÓN CRUZADA (5-Fold Cross-Validation):")
    for i, score in enumerate(metricas_cv):
        print(f"   - Pliegue {i+1}: Accuracy = {score:.4f}")
    print(f"\nExactitud Media (Mean Accuracy): {np.mean(metricas_cv):.4f}")
    print(f"Desviación Estándar (Std Deviation): {np.std(metricas_cv):.4f}")
    diferencia_estabilidad = abs(accuracy_test - np.mean(metricas_cv))
    print(f"Delta de Estabilidad (Test vs CV): {diferencia_estabilidad:.4f}")
    if diferencia_estabilidad > 0.10:
        print("Alerta: Existe riesgo de sobreajuste (overfitting). El modelo memoriza el set de test.")
    else:
        print("Confirmación: Modelo estable y generalizable. Baja variabilidad distribucional.")
    print("============================================")
    ruta_modelo = "modelo_clasificador_aguas.joblib"
    joblib.dump(modelo, ruta_modelo)
    print(f"\n[ÉXITO] Modelo persistido de forma modular en: '{ruta_modelo}'")
    print("============================================\n")
if __name__ == "__main__":
    ruta_datos = 'dataset_set_A_aguas_residuales.xlsx - Sheet1.csv'
    df_limpio = evaluar_calidad_datos(ruta_datos)
    ejecutar_pipeline_machine_learning(df_limpio)