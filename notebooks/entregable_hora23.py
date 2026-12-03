import pandas as pd

def cargar_datos():
    df = pd.read_csv("notebooks/datasets/finanzas_mensuales.csv")
    return df
def calcular_totales(df):
    total_ingresos = df["ingresos"].sum()
    total_gastos = df["gastos"].sum()
    total_ahorro = df["ahorro"].sum()
    return total_ingresos, total_gastos, total_ahorro
def obtener_mejores_meses(df):
    maximo = df["ahorro"].max()
    meses = df[df["ahorro"] == maximo]["mes"].tolist()
    return meses

def obtener_peores_meses(df):
    minimo = df["ahorro"].min()
    meses = df[df["ahorro"] == minimo]["mes"].tolist()
    return meses
def mostrar_resultados(df):
    totales = calcular_totales(df)
    mejor = obtener_mejores_meses(df)
    peor = obtener_peores_meses(df)
    print("Total ingresos:", totales[0])
    print("Total gastos:", totales[1])
    print("Total ahorro:", totales[2])
    print("Mejor mes:", mejor)
    print("Peor mes:", peor)
df = cargar_datos()
mostrar_resultados(df)