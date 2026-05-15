from app.domain.crianca import Crianca
from app.domain.brinquedo import Brinquedo
from app.domain.emprestimo import Emprestimo
from app.repositories.memoria import criancas, brinquedos, emprestimos


class BrinquedotecaService:

    def cadastrar_crianca(self, id: int, nome: str, idade: int):
        crianca = Crianca(id, nome, idade)
        criancas.append(crianca)
        return crianca

    def cadastrar_brinquedo(self, codigo: int, nome: str, faixa_etaria: int):
        brinquedo = Brinquedo(codigo, nome, faixa_etaria)
        brinquedos.append(brinquedo)
        return brinquedo

    def realizar_emprestimo(self, id: int, crianca_id: int, brinquedo_codigo: int):

        brinquedo = next(
            (b for b in brinquedos if b.codigo == brinquedo_codigo),
            None
        )

        if not brinquedo:
            raise ValueError("Brinquedo não encontrado")

        if not brinquedo.disponivel:
            raise ValueError("Brinquedo indisponível")

        emprestimo = Emprestimo(id, crianca_id, brinquedo_codigo)

        brinquedo.disponivel = False

        emprestimos.append(emprestimo)

        return emprestimo

    def devolver_brinquedo(self, emprestimo_id: int):

        emprestimo = next(
            (e for e in emprestimos if e.id == emprestimo_id),
            None
        )

        if not emprestimo:
            raise ValueError("Empréstimo não encontrado")

        if emprestimo.devolvido:
            raise ValueError("Brinquedo já devolvido")

        brinquedo = next(
            (b for b in brinquedos if b.codigo == emprestimo.brinquedo_codigo),
            None
        )

        brinquedo.disponivel = True
        emprestimo.devolvido = True

        return {
            "devolvido": True
        }
