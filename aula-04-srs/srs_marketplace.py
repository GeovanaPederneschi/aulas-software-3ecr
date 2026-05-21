from dataclasses import dataclass, field
from typing import List
from enum import Enum


class Prioridade(Enum):
    ALTA = "Alta"
    MEDIA = "Média"
    BAIXA = "Baixa"


@dataclass
class RequisitoFuncional:
    id: str
    nome: str
    descricao: str
    prioridade: Prioridade
    ator: str
    pre_condicao: str
    pos_condicao: str


@dataclass
class RequisitoNaoFuncional:
    id: str
    categoria: str
    descricao: str
    criterio_aceitacao: str


@dataclass
class SRS:
    projeto: str
    versao: str
    descricao: str
    requisitos_funcionais: List[RequisitoFuncional] = field(default_factory=list)
    requisitos_nao_funcionais: List[RequisitoNaoFuncional] = field(default_factory=list)

    def adicionar_rf(self, req: RequisitoFuncional):
        self.requisitos_funcionais.append(req)
        print(f"RF '{req.id}' adicionado!")

    def adicionar_rnf(self, req: RequisitoNaoFuncional):
        self.requisitos_nao_funcionais.append(req)
        print(f"RNF '{req.id}' adicionado!")

    def relatorio(self):
        print(f"\n{'='*50}")
        print(f"SRS — {self.projeto} v{self.versao}")
        print(f"{'='*50}")
        print(f"{self.descricao}\n")

        print(f"REQUISITOS FUNCIONAIS ({len(self.requisitos_funcionais)})")
        for rf in self.requisitos_funcionais:
            print(f"  [{rf.id}] {rf.nome} — Prioridade: {rf.prioridade.value}")
            print(f"    Ator: {rf.ator}")
            print(f"    {rf.descricao}\n")

        print(f"REQUISITOS NAO-FUNCIONAIS ({len(self.requisitos_nao_funcionais)})")
        for rnf in self.requisitos_nao_funcionais:
            print(f"  [{rnf.id}] {rnf.categoria}")
            print(f"    {rnf.descricao}")
            print(f"    Criterio: {rnf.criterio_aceitacao}\n")


def validar_requisito(rf: RequisitoFuncional) -> dict:
    return {
        "descricao_ok": len(rf.descricao) > 20,
        "pre_condicao_ok": rf.pre_condicao != "",
        "mensuravel": any(char.isdigit() for char in rf.descricao),
    }


# ---- SRS do FIAP Marketplace ----
srs = SRS(
    projeto="FIAP Marketplace",
    versao="1.0",
    descricao="Marketplace interno onde alunos podem vender produtos artesanais entre si."
)

srs.adicionar_rf(RequisitoFuncional(
    id="RF-001",
    nome="Cadastro de Produto",
    descricao="O sistema deve permitir que o aluno cadastre produtos com nome, preco e foto.",
    prioridade=Prioridade.ALTA,
    ator="Aluno Vendedor",
    pre_condicao="Aluno autenticado no sistema",
    pos_condicao="Produto listado no marketplace"
))

srs.adicionar_rf(RequisitoFuncional(
    id="RF-002",
    nome="Busca por Categoria",
    descricao="O sistema deve permitir buscar produtos por categoria com ate 50 resultados por pagina.",
    prioridade=Prioridade.ALTA,
    ator="Aluno Comprador",
    pre_condicao="Catalogo com pelo menos 1 produto cadastrado",
    pos_condicao="Lista de produtos filtrados exibida"
))

srs.adicionar_rf(RequisitoFuncional(
    id="RF-003",
    nome="Checkout",
    descricao="O sistema deve processar o pagamento e gerar confirmacao de compra em ate 5 segundos.",
    prioridade=Prioridade.ALTA,
    ator="Aluno Comprador",
    pre_condicao="Produto no carrinho e aluno autenticado",
    pos_condicao="Pedido registrado e vendedor notificado"
))

srs.adicionar_rnf(RequisitoNaoFuncional(
    id="RNF-001",
    categoria="Disponibilidade",
    descricao="O sistema deve estar disponivel 99,9% do tempo durante o semestre letivo.",
    criterio_aceitacao="Monitoramento com alerta para downtime acima de 8,7h/ano"
))

srs.adicionar_rnf(RequisitoNaoFuncional(
    id="RNF-002",
    categoria="Conformidade LGPD",
    descricao="Dados pessoais dos alunos devem ser armazenados conforme a LGPD.",
    criterio_aceitacao="Auditoria de seguranca semestral sem nao-conformidades"
))

srs.relatorio()

# Analise critica dos requisitos
print("--- Analise Critica dos Requisitos ---")
for rf in srs.requisitos_funcionais:
    resultado = validar_requisito(rf)
    status = "VALIDO" if all(resultado.values()) else "INVALIDO"
    print(f"{rf.id}: {status} — {resultado}")
