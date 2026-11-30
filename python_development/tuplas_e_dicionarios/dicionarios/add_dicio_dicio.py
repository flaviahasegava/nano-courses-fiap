# DICIONÁRIOS (ADICIONAR DICIONÁRIO DENTRO DE DICIONÁRIO)
# É usado para obter dados de um arquivo de JSON, consultar uma API ou quando os dados vem de um banco
contatos = {
  "Clark Kent":
    {"Celular": "123456",
     "Email": "super@krypton.com"},
  "Bruce Wayne":
    {"Celular": "654321",
     "Email": "bat@caverna.com.br"}
}

# A cada volta do loop for vai ser resgatado um item do meu dicionário maior
for item in contatos.items():
  print(item)

# OU
for nome, formas_contato in contatos.items(): # Chave = nome (a chave entra no nome, pois é o primeiro item, a ordem que foi escrita o dicionário, poderia ser outro nome de chave para "Clark e Bruce") / formas_contato = dicionário
  print(f"{nome} - {formas_contato}")

# OU 
for nome, formas_contato in contatos.items():
  print(f"Nome: {nome} | Celular: {formas_contato['Celular']}")

# Iteração
# Em "contatos.items()" pega todos os items do primeiro dicionário
# "nome" (chave) "Clark Kent" e "Bruce Wayne" é desempacotado na variável nome
# "formas_contato" (dicionário) "Celular" e "Email" é desempacotado dentro do objeto "formas_contato" que também é um dicionário
for nome, formas_contato in contatos.items():
  print(f"{nome}")

# Depois de exibir o nome, vai ser iterado pelas formas de contato, pedindo os items dela e desempacotando os itens entre o tipo de contato (Celular ou Email) e o contato (Número de celular e endereço de email)
  for tipo, contato in formas_contato.items():
    print(f"{tipo} - {contato}")
  print("-----------------------------")