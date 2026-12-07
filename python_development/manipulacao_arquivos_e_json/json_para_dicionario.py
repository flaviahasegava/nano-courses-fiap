# TRANSFORMAR O ARQUIVO JSON PARA DICIONÁRIO

# Importando o módulo JSON
import json


# Usando a função open para criar um objeto do tipo arquivo
arquivo = open("C:\\Users\\Flavi\\OneDrive\\Área de Trabalho\\arquivos\\agenda.json", "r", encoding="UTF-8")


# Colocando o conteúdo do arquivo em uma variável do tipo STRING
# Usar apenas print(type(arquivo.read())) # Usando o type percebe-se que todo conteúdo está sendo tratado como uma STRING / Como é apenas uma STRING não é possível usar dicionário (chave e valores), o Python não entende que é um dicionário, então é usado "json.loads(arquivo.read())" para o Python entender
# print(type(json.loads(arquivo.read()))) # Utilizando o LOADS ao verificar o type ele mostra que é um "DICT", ou seja, um dicionário
dicionario = json.loads(arquivo.read())

# Fechando o arquivo
arquivo.close()


# Usando o método LOADS para converter uma string no formato JSON em um dicionário
print(dicionario["Clark Kent"]) # Mostra apenas os dados do "Clark Kent"


# Comprovando que o objeto agenda é do tipo dicionário
# print(type(json.loads(arquivo.read())))