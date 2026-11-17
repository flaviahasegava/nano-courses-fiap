# DICIONÁRIOS (INSERÇÃO)
funcionarios = {}

while input("Quer inserir um funcionário? S-Sim e N-Não ").upper() != "N":
  nome = input("Informe o nome do funcionário: ")
  funcao = input("Informe a função do funcionário: ")

  funcionarios.update({nome:funcao}) # update -> Adiciona nova chave e valor ao dicionário

  # OU (funcionam da mesma forma)

  funcionarios[nome] = funcao

print(funcionarios)

# Não é possível ter duas chaves iguais, então caso o usuário digite chaves e valores iguais, ele mantém apenas um 