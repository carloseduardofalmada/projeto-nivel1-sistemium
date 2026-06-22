from models.funcionario import Funcionario


def test_criar_funcionario():

    funcionario = Funcionario(
        "Carlos",
        "Desenvolvedor",
        3000
    )

    assert funcionario.nome == "Carlos"
    assert funcionario.cargo == "Desenvolvedor"
    assert funcionario.salario == 3000