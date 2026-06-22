from servicos.funcionario_servico import (
    cadastrar,
    listar,
    buscar,
    remover,
    atualizar_salario
)

def exibir_menu():
    print("\n===== SISTEMA DE FUNCIONÁRIOS =====")
    print("1. Cadastrar funcionário")
    print("2. Listar funcionários")
    print("3. Buscar funcionário")
    print("4. Atualizar salário")
    print("5. Remover funcionário")
    print("6. Sair")

while True:
    exibir_menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":

        nome = input("Nome do funcionário: ")
        cargo = input("Cargo do funcionário: ")

        try:
            salario = float(input("Salário do funcionário: "))

            if salario < 0:
                print("O salário não pode ser negativo.")
                continue
            cadastrar(nome, cargo, salario)

            print(f"Funcionário cadastrado com sucesso!")

        except ValueError:
            print("Salário inválido. Por favor, insira um número válido.")

    elif opcao == "2":
        funcionarios = listar()

        if not funcionarios:
            print("Nenhum funcionário cadastrado.")
        else:
            for funcionario in funcionarios:
                print(funcionario)
    
    elif opcao == "3":
        nome = input("Nome do funcionário: ")
        funcionario = buscar(nome)

        if funcionario:
            print(f"O {funcionario} está cadastrado.")
        else:
            print("Funcionário não encontrado.")
    
    elif opcao == "4":
        nome = input("Nome do funcionário: ")

        try:
            novo_salario = float(input("Novo salário: "))

            if atualizar_salario(nome, novo_salario):
                print("Salário atualizado com sucesso!")
            else:
                print("Funcionário não encontrado.")
            
        except ValueError:
            print("Salário inválido. Por favor, insira um número válido.")

    elif opcao == "5":
        nome = input("Nome do funcionário: ")
        
        if remover(nome):
            print("Funcionário removido com sucesso!")
        else:
            print("Funcionário não encontrado.")
        
    elif opcao == "6":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Por favor, escolha uma opção válida.")