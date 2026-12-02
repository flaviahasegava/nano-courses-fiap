# LEITURA DE ARQUIVOS
# Usando a função open para criar um objeto do tipo arquivo 
arquivo = open("c:\\users\\Flavi\\OneDrive\\Área de Trabalho\\arquivos\\arquivo.txt", "r", encoding="UTF-8")


# Printando o conteúdo do objeto arquivo
# print(arquivo.read())


# Printando uma linha do arquivo
# print(arquivo.readline()) # Print objeto arquivo, "readline" lê uma linha do arquivo / Observação: lê também as quebras de linha do arquivo


# Printando outra linha do arquivo
# print(arquivo.readline()) # "readline" caso já tenha lido uma linha anterior, ele lê a próxima linha


# Passando o conteúdo do arquivo para uma lista 
lista_linhas = arquivo.readlines()


# Comprovando o tipo do objeto linhas_do_arquivo
print(type(lista_linhas)) # O método "readlines" retorna o conteúdo do arquivo de texto em formato de uma lista. Sendo uma lista, é possível colocar em ordem, inverter a ordem e iterar cada um dos itens
print(lista_linhas)


# Colocando a lista em ordem alfabética
lista_linhas.sort() # O .sort() é um método exclusivo das listas em Python usado para organizar seus elementos em ordem crescente — alfabética (A a Z) para textos ou do menor para o maior para números — modificando a própria lista original diretamente na memória
print(lista_linhas)


# Exibindo uma linha por vez, utilizando o loop for e o método readlines()
for linha in lista_linhas:
  print(linha)


# Fechando o arquivo 
arquivo.close()