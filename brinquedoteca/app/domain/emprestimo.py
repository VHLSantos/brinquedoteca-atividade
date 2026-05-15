class Emprestimo:
    def __init__(self, id: int, crianca_id: int, brinquedo_codigo: int):
        self.id = id
        self.crianca_id = crianca_id
        self.brinquedo_codigo = brinquedo_codigo
        self.devolvido = False
