class Funcionario:

    def __init__(self, nome, cargo, salario):
        self.nome = nome
        self.cargo = cargo
        self.salario = salario

    def __str__(self):
        return (
            f"Nome: {self.nome} | "
            f"Cargo: {self.cargo} | "
            f"Salário: R$ {self.salario:.2f}"
        )