from models.funcionario import Funcionario

funcionarios = []


def cadastrar(nome, cargo, salario):
    funcionario = Funcionario(nome, cargo, salario)
    funcionarios.append(funcionario)


def listar():
    return funcionarios


def buscar(nome):
    for funcionario in funcionarios:
        if funcionario.nome.lower() == nome.lower():
            return funcionario

    return None


def remover(nome):
    funcionario = buscar(nome)

    if funcionario:
        funcionarios.remove(funcionario)
        return True

    return False


def atualizar_salario(nome, novo_salario):
    funcionario = buscar(nome)

    if funcionario:
        funcionario.salario = novo_salario
        return True

    return False