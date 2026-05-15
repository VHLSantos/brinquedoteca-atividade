class Brinquedo:
    def __init__(self, codigo: int, nome: str, faixa_etaria: int):
        if not nome.strip():
            raise ValueError("Nome inválido")

        if faixa_etaria <= 0:
            raise ValueError("Faixa etária inválida")

        self.codigo = codigo
        self.nome = nome
        self.faixa_etaria = faixa_etaria
        self.disponivel = True
