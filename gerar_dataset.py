import pandas as pd
import random
from datetime import datetime, timedelta

clientes = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo", "Fernanda", "Gabriel", "Helena"]
produtos = ["Camiseta", "Calça", "Tênis", "Jaqueta", "Vestido", "Boné"]

dados = []

for i in range(10000):
    cliente = random.choice(clientes)
    produto = random.choice(produtos)
    quantidade = random.randint(1,5)
    preco = random.randint(50,300)

    data = datetime(2023,1,1) + timedelta(days=random.randint(0,365))

    dados.append({
        "cliente": cliente,
        "produto": produto,
        "quantidade": quantidade,                   
        "preco_unitario": preco,
        "data_venda": data
    })

df = pd.DataFrame(dados)

df.to_csv("vendas_fashionstore.csv", index=False)

print("Dataset criado com sucesso!")