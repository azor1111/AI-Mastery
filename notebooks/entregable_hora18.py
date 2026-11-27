import pandas as pd

# HORA 18 - Financial Data Analyzer v1
df = pd.read_csv("datasets/finanzas_mensuales.csv")

print("=== 1. Primeros registros ===")
print(df.head())

print("\n=== 2. Forma ===")
print(df.shape)

print("\n=== 3. Resumen ===")
print(df.describe())

print("\n=== 4. Nulos ===")
print(df.isnull().sum())

print("\n=== 5. Meses con ahorro > 700 ===")
print(df[df["ahorro"] > 700][["mes", "ahorro"]])

print("\n=== 6. Ordenado por ahorro de mayor a menor ===")
print(df.sort_values("ahorro", ascending=False)[["mes", "ingresos", "gastos", "ahorro"]])

print("\n=== 7. Conclusiones ===")
print(f"Ahorro medio: {df['ahorro'].mean()}")
print(f"Meses con mayor ahorro ({df['ahorro'].max()}):")
print(df[df["ahorro"] == df["ahorro"].max()][["mes", "ahorro"]])
print(f"Meses con menor ahorro ({df['ahorro'].min()}):")
print(df[df["ahorro"] == df["ahorro"].min()][["mes", "ahorro"]])