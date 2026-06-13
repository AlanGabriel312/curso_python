import pandas as pd

# =========================
# 1. "Banco de dados fake"
# =========================
dados = {
    "id": [1, 2, 3, 4, 5],
    "produto": ["Teclado", "Mouse", "Monitor", "Cadeira", "Notebook"],
    "quantidade": [2, 3, 1, 1, 1],
    "preco": [120, 80, 900, 450, 3500]
}

df = pd.DataFrame(dados)

# =========================
# 2. Mostrar dados
# =========================
print("📊 Dados originais:")
print(df)

# =========================
# 3. Criar coluna calculada
# =========================
df["total"] = df["quantidade"] * df["preco"]

# =========================
# 4. Análises básicas
# =========================
print("\n💰 Dados com total:")
print(df)

print("\n📈 Total geral vendido:")
print(df["total"].sum())

print("\n📊 Média de preço:")
print(df["preco"].mean())

print("\n🏆 Produto mais caro:")
print(df.loc[df["preco"].idxmax()])