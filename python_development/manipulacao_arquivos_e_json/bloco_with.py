# Bloco WITH
# Manipular um recurso e quando terminar esse recurso fecha sozinho
# Usa quando abre um arquivo de texto com open e esquece de fechar com "arquivo.close()"
# Não precisa mais usar o "arquivo.close()", garante que o arquivo será fechado assim que terminar, mesmo que aconteça um erro no meio do código 
# Serve para manipular arquivos de texto para leitura ou gravação

with open("C:\\users\\Flavi\\OneDrive\\Área de Trabalho\\arquivos\\arquivo.txt", "r", encoding="UTF-8") as arquivo: # "as" -> Depois de escrever o open, indica o objeto que vai receber o resultado do open, por exemplo "as"
# Ou seja, o resultado da abertura (with open...) é armazenado dentro do arquivo "arquivo"
  print(arquivo.read())