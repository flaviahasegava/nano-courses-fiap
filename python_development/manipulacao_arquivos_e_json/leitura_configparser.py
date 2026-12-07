# CONFIGPARSER
import configparser
import os # Pacote que lida com sistemas operacionais

# Para fazer a leitura de um arquivo de configuração (ini), é preciso criar um objeto 
config = configparser.ConfigParser() # Significa que meu objeto config tem as capacidades de um configparser, ou seja, ele é um objeto que vai ter todos os métodos e os recursos para abrir ou gravar um arquivo .ini

config_file = "C:\\Users\\Flavi\\OneDrive\\Área de Trabalho\\nano-courses-fiap\\python_development\\manipulacao_arquivos_e_json\\exemplo_arquivo_ini_config.ini" # Caminho do meu arquivo foi colocado dentro do objeto "config_file" apenas facilitar a leitura, ao invés de colocar o caminho inteiro logo abaixo


# Pedir para o Python testar se um arquivo existe não, pois é necessário que o arquivo exista para mostrar as configurações
if not os.path.exists(config_file):
  raise FileNotFoundError(f"The configuration file {config_file} does not exist.") # Usa o pacote OS (import os), mostra uma mensagem de erro caso o arquivo não exista


# Lê o arquivo de configuração
config.read(config_file) # "config_file" O caminho do meu arquivo de texto


# Exibindo o tipo do objeto config
print(type(config))


# Acessando as configurações
print(config["general"]["app_name"]) # Para mostrar as configurações é necessário colocar a seção e a configuração que está no arquivo .ini (exemplo_arquivo_ini_config.ini)


# Exibindo todas as config.sections e as config.items(section) com loop
for secao in config.sections():
  print(secao)

  for chave, valor in config.items(secao):
    print(f"{chave} - {valor}")