class Crianca:
    def __init__(self, id: int, nome: str, idade: int):
        if not nome.strip():
            raise ValueError("Nome inválido")

        if idade <= 0:
            raise ValueError("Idade inválida")

        self.id = id
        self.nome = nome
        self.idade = idade
