import pandas as pd
import matplotlib.pyplot as plt

def cargar_datos():
    df = pd.read_csv("notebooks/datasets/finanzas_mensuales.csv")
    return df
    
def calcular_totales(df):
    total_ingresos = df["ingresos"].sum()
    total_gastos = df["gastos"].sum()
    total_ahorro = df["ahorro"].sum()
    return total_ingresos, total_gastos, total_ahorro


def obtener_mejores_meses(df):
    mejores = df.sort_values("ahorro", ascending=False).head(2)
    return mejores

def obtener_peores_meses(df):
    peores = df.sort_values("ahorro", ascending=True).head(2)
    return peores
def visualizar_ahorro(df):
    plt.figure(figsize=(10, 5))
    plt.bar(df["mes"], df["ahorro"])
    plt.title("Ahorro mensual")
    plt.xlabel("Mes")
    plt.ylabel("Ahorro")
    plt.show()


def visualizar_finanzas(df):
    plt.figure(figsize=(10, 5))
    plt.plot(df["mes"], df["ingresos"], label="Ingresos")
    plt.plot(df["mes"], df["gastos"], label="Gastos")
    plt.plot(df["mes"], df["ahorro"], label="Ahorro")
    plt.title("Ingresos vs Gastos vs Ahorro")
    plt.xlabel("Mes")
    plt.ylabel("Monto")
    plt.legend()
    plt.show()


def mostrar_resultados():
    df = cargar_datos()
    total_ingresos, total_gastos, total_ahorro = calcular_totales(df)
    print("Total ingresos:", total_ingresos)
    print("Total gastos:", total_gastos)
    print("Total ahorro:", total_ahorro)
    print("Mejores meses por ahorro:")
    print(obtener_mejores_meses(df))
    print("Peores meses por ahorro:")
    print(obtener_peores_meses(df))
    visualizar_ahorro(df)
    visualizar_finanzas(df)
mostrar_resultados()
