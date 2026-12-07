# TRANSFORMAR O DICIONÁRIO PARA ARQUIVO JSON

# COMO PEGAR O CONTEÚDO QUE ESTÁ EM UM OBJETO DO PYTHON E COLOCAR EM UM ARQUIVO DE TEXTO JÁ NO FORMATO JSON

# Importando o módulo JSON
import json # Sempre no começo do arquivo


# Criando um dicionário para usarmos como exemplo / Dicionário de dicionários ("Clark Kent" chave e valor é um segundo dicionário "Celular e Email")
contatos = {
  "Clark Kent":
    {"Celular": "123456",
      "Email": "super@krypton.com"},
  "Bruce Wayne":
    {"Celular": "654321",
      "Email": "bat@caverna.com.br"},
}


# Convertendo o dicionário para uma string o formato json / Transformar em um texto para gravar dentro do arquivo
conteudo_string = json.dumps(contatos, indent=4, ensure_ascii=False) # Método "dumps" - Dump String -> Dump é quando é feito um despejo, quando pega um conteúdo de um lugar e joga para o outro. O método dumps pega o conteúdo e joga para o formato string, transforma o meu dicionário em um texto
# print pode ser usado para mostrar o que está escrito no console -> print(json.dumps(contatos, indent=4, ensure_ascii=False))

# É possível ter um conflito no formato que estamos usando para escrever o nosso dicionário e o formato dele de string / Suporta acentos ou não

# indent=4 -> da 4 espaços em branco antes de iniciar uma nova linha (Identação)
# ensure_ascii=False -> "ascii" é um padrão de representação de caracteres para o computador / "False" significa que os acentos não sejam convertidos pelo tipo de representação ASCII


# O QUE ACONTECE SEM O USO DO DUMPS
# Sem o json.dumps(), os dados continuam sendo um dicionário (ou lista) nativo do Python em vez de uma string no formato JSON válido. Isso impede a gravação direta em arquivos e quebra a comunicação com APIs ou outros sistemas



# Criando um arquivo
arquivo = open("C:\\users\\Flavi\\OneDrive\\Área de Trabalho\\arquivos\\agenda.json", "w", encoding="UTF-8")


# Escrevendo o JSON dentro do arquivo 
arquivo.write(conteudo_string) # arquivo.write() -> O que vai ser guardado no arquivo


# Fechando o arquivo
arquivo.close()