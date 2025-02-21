import pandas as pd

# 3.1 consolidacion de datos
def cargar_datos(viajes_path, mediciones_path):
    """
    3.1.1 carga los archivos csv y los une en un solo dataframe
    """
    print("3.1.1 cargando datos...")
    
    try:
        # 3.1.1.1 leer archivos csv
        viajes_df = pd.read_csv(viajes_path)
        mediciones_df = pd.read_csv(mediciones_path)
        print("datos cargados correctamente.")
    except FileNotFoundError as e:
        print(f"error: no se encontro el archivo {e.filename}")
        return None
    
    # 3.1.2 estandarizar los nombres de las columnas
    viajes_df.columns = viajes_df.columns.str.lower().str.replace(" ", "_")
    mediciones_df.columns = mediciones_df.columns.str.lower().str.replace(" ", "_")
    
    # 3.1.3 unir ambos archivos usando la columna 'id'
    df_combinado = pd.merge(mediciones_df, viajes_df, on="id", how="left")
    
    # 3.1.4 verificar nombres de columnas despues de la fusion
    print("columnas despues de la fusion:", df_combinado.columns)
    
    return df_combinado

# 3.1.5 estandarizar los nombres de las variables
def estandarizar_nombres(df):
    """
    3.1.5 convierte nombres de variables a minusculas y sin caracteres especiales
    """
    print("3.1.5 estandarizando nombres de variables...")
    df.columns = df.columns.str.replace("[^a-z0-9_]", "", regex=True)
    if "variable" in df.columns:
        df["variable"] = df["variable"].str.lower().str.replace(" ", "_").str.replace("[^a-z0-9_]", "", regex=True)
    
    return df

# 3.2 que dicen los datos
def analizar_datos(df):
    """
    3.2 genera resumenes de los datos procesados
    """
    print("3.2 analizando datos...")
    
    # 3.2.1 determinar el crucero con mas datos
    if "cruise" in df.columns:
        crucero_mas_datos = df["cruise"].value_counts().idxmax()
        print(f"3.2.1 el crucero con mas datos es: {crucero_mas_datos}")
    else:
        print("advertencia: la columna 'cruise' no existe en los datos")
    
    # 3.2.2 encontrar la hora del dia con mas muestreos
    if "yyyy-mm-ddthh:mm:ss.sss" in df.columns:
        df["fecha"] = pd.to_datetime(df["yyyy-mm-ddthh:mm:ss.sss"], errors='coerce')
        df["hora"] = df["fecha"].dt.hour
        hora_mas_muestreos = df["hora"].value_counts().idxmax()
        print(f"3.2.2 la hora con mas muestreos es: {hora_mas_muestreos}:00 horas")
    else:
        print("advertencia: la columna 'fecha' no existe en los datos")
    
    # 3.2.3 calcular promedios por rangos de profundidad
    if "depth_m" in df.columns and "valor" in df.columns:
        df["rango_profundidad"] = pd.cut(df["depth_m"], bins=range(0, int(df["depth_m"].max()) + 10, 10))
        promedio_variables = df.groupby(["rango_profundidad", "cruise", "variable"])["valor"].mean().reset_index()
        print("3.2.3 valores promedio calculados por rangos de profundidad.")
        return promedio_variables
    else:
        print("advertencia: las columnas necesarias para el analisis no existen")
        return None

# guardar los datos procesados en un archivo csv
def guardar_datos(df, output_path):
    """
    3.3 guarda el dataframe en un archivo csv
    """
    if df is not None:
        df.to_csv(output_path, index=False)
        print(f"3.3 archivo guardado en {output_path}")
    else:
        print("3.3 no hay datos para guardar.")

if __name__ == "__main__":
    # definir rutas de archivos
    viajes_path = r"C:\Users\ignac\Desktop\Prueba Técnica Ignacio Atal\pregunta_3\viajes_dd8a0ac9e2.csv"
    mediciones_path = r"C:\Users\ignac\Desktop\Prueba Técnica Ignacio Atal\pregunta_3\mediciones_4be6910e87.csv"
    output_path = "datos_procesados.csv"
    
    print("iniciando el procesamiento de datos...")
    
    # 3.1 cargar y procesar datos
    datos = cargar_datos(viajes_path, mediciones_path)
    
    # 3.1.5 estandarizar nombres de variables
    if datos is not None:
        datos = estandarizar_nombres(datos)
    
    # 3.2 analizar datos
    if datos is not None:
        resumen = analizar_datos(datos)
    
    # 3.3 guardar resultados del analisis
    if resumen is not None:
        guardar_datos(resumen, "resumen_datos.csv")

        #Me falto tiempo en esto 
    
    print("proceso finalizado.")