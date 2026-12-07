# ARQUIVOS (MÉTODOS DE MANIPULAÇÃO)
# 'r' Abrir para leitura (modo padrão)
# 'w' Abrir para a escrita, sobrescrevendo o conteúdo
# 'x' Abrir para a criação de arquivo, gerando uma falha se existir um arquivo de mesmo nome
# 'a' Abrindo para escrita, anexando o novo conteúdo ao final do conteúdo já existente
# 'b' Abrir em modo binário
# 't' Abrir em modo de texto (modo padrão)
# '+' Abrir para atualização (escrita e leitura)

# Criando uma variável de texto
conteudo = "Há muito tempo atrás em uma galáxia muito, muito distante..."

# Manipular um arquivo de texto usando a função open para criar um objeto do tipo arquivo
# Cria um arquivo de texto dentro da pasta que foi indicado
# arquivo = open("c:\\users\\Flavi\\OneDrive\\Área de Trabalho\\arquivos\\arquivo_texto.txt", "w", encoding="UTF-8") # Indicar para a função open que quer uma escrita e que é possível manipular o conteúdo dentro / a codificação não é obrigatória, mas é recomendável usar um padrão nos arquivos que forem gerados (como UTF-8)


# Escrevendo o conteúdo da variável conteúdo dentro do arquivo "w"
# arquivo.write(conteudo)


# Escrevendo o conteúdo da variável conteúdo dentro do arquivo em modo "a" / "a" - append, ou seja, anexar, acrescentar ou juntar
# Acrescentar um novo texto dentro do arquivo de texto já existente
arquivo = open("C:\\Users\\Flavi\\OneDrive\\Área de Trabalho\\arquivos\\arquivo_texto.txt", "a", encoding="UTF-8")

arquivo.write("\nTeste novo texto") # "\n" pular uma linha


# Fechando o arquivo
arquivo.close()