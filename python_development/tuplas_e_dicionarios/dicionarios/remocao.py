# DICIONÁRIOS (REMOÇÃO)
dicionario = {
  "Yoda": "Mestre Jedi",
  "Mace Windu": "Mestre Jedi",
  "Anakin Skywalker": "Cavaleiro Jedi",
  "R2-D2": "Dróide",
  "Dex": "Balconista",
}
print(dicionario)


# REMOVER ITEM ESPECÍFICO
# Remover um item do dicionário (Caso utilizar novamente o pop e o pint, não será possível remover novamente com o pop o "Yoda", vai dar erro, pois já foi tirado)
dicionario.pop("Yoda")
print(dicionario)


# Remover o último item do dicionário / Remove a última chave e valor
dicionario.popitem()
print(dicionario)


# Remover todos os itens do dicionário
dicionario.clear()
print(dicionario)
