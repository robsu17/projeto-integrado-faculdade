optionSelected = -1

listaPacientes = []

def main():
  while optionSelected != 0:
    showOptions()


def selectOption(option):
  global optionSelected
  if option == "1":
    cadastrarPaciente()
    optionSelected = 1
  elif option == "2":
    estatisticas()
    optionSelected = 2
  elif option == "3":
    buscarPaciente()
    optionSelected = 3
  elif option == "4":
    listarPacientes()
    optionSelected = 4
  elif option == "5":
    print("Saindo do sistema...")
    optionSelected = 0
  else:
    print("Opção inválida. Tente novamente.")

  
def showOptions():
  print("===SISTEMA CLÍNICA VIDA+===")
  print("1. Cadastrar Paciente")
  print("2. Ver estatísticas")
  print("3. Buscar paciente")
  print("4. Listar todos os pacientes")
  print("5. Sair")
  option = input("Escolha uma opção: ")
  selectOption(option)

def buscarPaciente():
  global listaPacientes
  nomeBusca = input("Digite o nome do paciente que deseja buscar: ")
  encontrados = [p for p in listaPacientes if p['nome'].lower() == nomeBusca.lower()]
  if encontrados:
    print("===PACIENTES ENCONTRADOS===")
    for paciente in encontrados:
      print(f"Nome: {paciente['nome']}, Idade: {paciente['idade']}, Telefone: {paciente['telefone']}")
    print("===========================")
  else:
    print("Nenhum paciente encontrado com esse nome.")

def cadastrarPaciente():
  global listaPacientes
  print("===CADASTRO DE PACIENTE===")
  nome = input("Nome: ")
  idade = input("Idade: ")
  telefone = input("Telefone: ")
  paciente = {
    "nome": nome,
    "idade": idade,
    "telefone": telefone
  }
  listaPacientes.append(paciente)
  print("Paciente cadastrado com sucesso!")
  print("===========================")

def listarPacientes():
  global listaPacientes
  print("===LISTA DE PACIENTES===")
  for index, paciente in enumerate(listaPacientes):
    print(f"Paciente {index + 1}: Nome: {paciente['nome']}, Idade: {paciente['idade']}, Telefone: {paciente['telefone']}")
  print("========================")

def estatisticas():
  global listaPacientes
  totalPacientes = len(listaPacientes)
  idadeMedia = sum(int(p['idade']) for p in listaPacientes) / totalPacientes if totalPacientes > 0 else 0
  pacienteMaisNovo = min(listaPacientes, key=lambda p: int(p['idade'])) if totalPacientes > 0 else None
  pacienteMaisVelho = max(listaPacientes, key=lambda p: int(p['idade'])) if totalPacientes > 0 else None
  print("===ESTATÍSTICAS DOS PACIENTES===")
  print(f"Total de pacientes: {totalPacientes}")
  print(f"Idade média: {idadeMedia:.2f}")
  if pacienteMaisNovo:
    print(f"Paciente mais novo: {pacienteMaisNovo['nome']} ({pacienteMaisNovo['idade']} anos)")
  if pacienteMaisVelho:
    print(f"Paciente mais velho: {pacienteMaisVelho['nome']} ({pacienteMaisVelho['idade']} anos)")
  print("================================")
main()