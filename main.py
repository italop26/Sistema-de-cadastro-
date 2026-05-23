usuarios = [] # Lista dos dados que vão entrar

#Função para cadastrar
def cadastrar():
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    usuario = {
        "nome": nome,
        "idade": idade
    }

    usuarios.append(usuario)
# Relatório dos Cadastros
def listar():
    print("Usuários cadastrados:")

    for u in usuarios:
        print(f"Nome: {u['nome']} | Idade: {u['idade']}")
#Loop do sistema
while True:
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        break

    else:
        print("Opção inválida")
#Lista dos dados cadatrados do dia
listar()
print("Fim do programa")