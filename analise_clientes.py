import pandas as pd
import matplotlib.pyplot as plt
dados = []



df = pd.read_csv("vendas_fashionstore.csv")
df["faturamento"] = df["quantidade"] * df["preco_unitario"]
print(df.head())

faturamento_total = df["faturamento"].sum()
print("faturamento total:", faturamento_total)

produtos_vendidos = df.groupby("produto")["quantidade"].sum()
print(produtos_vendidos)

clientes = df.groupby("cliente")["faturamento"].sum()
print(clientes)

faturamento_produtos = df.groupby("produto")["faturamento"].sum()
print(faturamento_produtos)
faturamento_produtos = faturamento_produtos.sort_values(ascending=False)
print("produtos que geraram mais faturamento:", faturamento_produtos)


#print(df.columns)

produto_mais_vendido = produtos_vendidos.idxmax()
print("produto mais vendido:", produto_mais_vendido)

ranking_produtos = produtos_vendidos.sort_values(ascending=False)
print(ranking_produtos)

#top5 = produtos_vendidos.sort_values(ascending=False).head(5)
#print(top5)

cliente_maior_faturamento = clientes.idxmax()
print("cliente que mais gerou faturamento:", cliente_maior_faturamento)
top5_clientes = clientes.sort_values(ascending=False).head(5)
print(top5_clientes)

cliente_mais_comprou = clientes.idxmax()
print("cliente que mais comprou:", cliente_mais_comprou)
top5_clientes_mais_compras = clientes.sort_values(ascending=False).head(5)
print("clientes que mais compraram produtos:", top5_clientes_mais_compras)

ticket_medio = clientes.groupby("cliente").mean("faturamento").sort_values(ascending=False)
print("ticket medio cliente:", ticket_medio)


df["data_venda"] = pd.to_datetime(df["data_venda"])
df["mes"] = df["data_venda"].dt.month
vendas_mes = df.groupby("mes")["faturamento"].sum()
print(vendas_mes)
melhor_mes = vendas_mes.idxmax()
print("melhor mes faturavel:", melhor_mes)
top5_mes = vendas_mes.sort_values(ascending=False).head(6)
print("Os 5 melhores meses:", top5_mes)

fig, axs = plt.subplots(2, 2, figsize=(14,10))

#  Faturamento mensal
axs[0,0].bar(vendas_mes.index, vendas_mes.values)
axs[0,0].set_title("Faturamento mensal")

#  Top clientes
axs[0,1].barh(top5_clientes.index, top5_clientes.values, color = "violet")
axs[0,1].set_title("Top clientes")
axs[0,1].invert_yaxis()

#  Produtos por faturamento
axs[1,0].bar(faturamento_produtos.index, faturamento_produtos.values, color = "darkorange")
axs[1,0].set_title("Produtos por faturamento")

#  Produtos por quantidade
axs[1,1].bar(ranking_produtos.index, ranking_produtos.values, color = "green")
axs[1,1].set_title("Produtos por quantidade")

plt.tight_layout()
plt.show()




