# FUNÇÃO OPEN
# É uma função nativa do Python usada para abrir arquivos armazenados no disco (como .txt, .json ou .csv), permitindo que seu programa leia conteúdos existentes ou grave novos dados

# A função open() apenas abre uma "ponte" (um objeto de conexão) entre o Python e o arquivo no disco, mas ainda não traz o texto para dentro do programa. O método .read() serve para extrair o conteúdo de texto de dentro desse objeto e transformá-lo em uma string (str) comum, permitindo que exiba na tela ou manipule o que está escrito no arquivo

# Se usar print(arquivo) diretamente, sem o .read(), o Python exibe apenas os detalhes técnicos da conexão, e não o texto do documento



# Usando a função open para criar um objeto do tipo arquivo
arquivo = open("c:\\users\\Flavi\\OneDrive\\Área de Trabalho\\arquivos\\arquivo.txt", "r", encoding="UTF-8") # "r" indica READ, tipo de leitura ou tipo de abertura / Existem vários tipos de leitura
# r - Read serve para abrir um arquivo existente apenas para ler o seu conteúdo, sem permitir nenhuma alteração nele / Retorna tudo em uma única string
# encoding="UTF-8" - Codificação usada no meu arquivo para ser possível mostrar caracteres com acento, ç, etc


# Verificando o tipo do objeto arquivo
print(type(arquivo))


# Printando o objeto arquivo
print(arquivo) # Exibe o tipo do objeto "TextIOWrapper", nome do arquivo, caminho do arquivo, tipo que foi usado na abertura (forma de manipulação do arquivo, se foi aberto para escrever dentro dele, para ler algo dentro ou substituir um conteúdo ou juntar o conteúdo, existem várias formas de manipular um arquivo, é preciso indicar na função open qual forma está sendo usada) e a codificação / Caso não seja indicado a manipulação do arquivo / tipo de leitura, é mostrado o padrão

# "encoding" - O computador precisa de padrões para funcionar, e para representar arquivos de texto ele usa padrões de codificação, é assim que o computador sabe o que é uma letra "E" acentuada ou uma letra "A", Ç ou espaço em branco. Existem vários formatos de codificação e podemos ou não passar para o Python qual é o formato de codificação que queremos que ele use ao manipular um arquivo. Caso não use nenhum formato ele vai assumir um formato padrão


# Printando o conteúdo do objeto arquivo
print(arquivo.read()) # Ler o que está dentro do arquivo


# Fechando o arquivo
arquivo.close() # Essencial para fechar o recurso/arquivo, evitar erros