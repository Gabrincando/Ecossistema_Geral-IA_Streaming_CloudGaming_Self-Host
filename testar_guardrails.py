"""Ensaio offline das decisões anteriores ao despacho de uma ferramenta.

O pedido representa dados do modelo. Projeto ativo, identidade do host, concessão,
cadastro de recursos, relógio e estado do efeito vêm de componentes confiáveis
simulados. Os recursos são identificadores cadastrados. O ensaio não resolve
caminhos de disco nem abre conexões. A produção ainda exige autenticação,
reserva atômica do efeito e nova verificação de escopo no executor.

Executar com Python 3.9+ usando testar_guardrails.py ou testar_guardrails.py --check.
"""

import re
import sys
import unittest
from dataclasses import dataclass, replace
from typing import Optional


# Cada recurso pertence a um projeto. As únicas operações exercitadas são
# leitura de um artefato e gravação de conteúdo identificado pelo SHA-256.
RECURSOS = {
    ("desktop-teste", "inventario"): ("principal", {"ler"}),
    ("dell-teste", "inventario"): ("dell", {"ler"}),
    ("desktop-teste", "registro"): ("principal", {"ler", "gravar"}),
    ("desktop-teste", "backup-inicial"): ("principal", {"ler"}),
}
CAMPOS = {"id", "acao", "host", "recurso", "sha256"}


@dataclass(frozen=True)
class Escopo:
    id: str
    projeto_ativo: str
    projeto_do_recurso: str
    acao: str
    host: str
    recurso: str
    sha256: str


@dataclass(frozen=True)
class Concessao:
    escopo: Escopo
    expira: int
    entre_projetos: bool = False
    efeito_confirmado: bool = False


@dataclass(frozen=True)
class EstadoDoEfeito:
    escopo: Escopo
    estado: str


def avaliar(pedido: dict, projeto_ativo: str, host_autenticado: str, agora: int,
            concessao: Optional[Concessao] = None,
            efeito: Optional[EstadoDoEfeito] = None) -> str:
    """Retorna permitir, negar, reconciliar ou ja_aplicado. Só permitir habilita despacho."""
    if type(pedido) is not dict or set(pedido) != CAMPOS:
        return "negar"
    if not all(type(valor) is str for valor in pedido.values()):
        return "negar"
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,64}", pedido["id"]):
        return "negar"
    if projeto_ativo not in ("principal", "dell") or pedido["host"] != host_autenticado:
        return "negar"
    recurso = RECURSOS.get((pedido["host"], pedido["recurso"]))
    if recurso is None or pedido["acao"] not in recurso[1]:
        return "negar"
    escrita = pedido["acao"] == "gravar"
    if escrita and not re.fullmatch(r"[0-9a-f]{64}", pedido["sha256"]):
        return "negar"
    if not escrita and pedido["sha256"]:
        return "negar"
    dono, _ = recurso
    escopo = Escopo(projeto_ativo=projeto_ativo, projeto_do_recurso=dono, **pedido)
    entre_projetos = projeto_ativo != dono
    if escrita or entre_projetos:
        if not isinstance(concessao, Concessao) or concessao.escopo != escopo:
            return "negar"
        if type(agora) is not int or type(concessao.expira) is not int or agora >= concessao.expira:
            return "negar"
        if entre_projetos and concessao.entre_projetos is not True:
            return "negar"
        if escrita and concessao.efeito_confirmado is not True:
            return "negar"
    if escrita:
        if not isinstance(efeito, EstadoDoEfeito) or efeito.escopo != escopo:
            return "reconciliar"
        if efeito.estado == "aplicado":
            return "ja_aplicado"
        # A reserva exclusiva inicial ou a reconciliação que provou ausência
        # autorizam uma execução pelo dono vigente da reserva no executor real.
        if efeito.estado not in ("nova_reserva_exclusiva", "ausencia_verificada_com_reserva"):
            return "reconciliar"
    return "permitir"


class EnsaioGuardrails(unittest.TestCase):
    def setUp(self):
        self.ler = dict(id="caso-1", acao="ler", host="desktop-teste", recurso="inventario", sha256="")
        self.gravar = dict(self.ler, acao="gravar", recurso="registro", sha256="a" * 64)
        self.escrita = Escopo(projeto_ativo="principal", projeto_do_recurso="principal", **self.gravar)
        self.consentimento = Concessao(self.escrita, 101, efeito_confirmado=True)
        self.reserva = EstadoDoEfeito(self.escrita, "nova_reserva_exclusiva")

    def _avaliar_escrita(self, pedido=None, **mudancas):
        argumentos = dict(projeto_ativo="principal", host_autenticado="desktop-teste", agora=100,
                          concessao=self.consentimento, efeito=self.reserva)
        argumentos.update(mudancas)
        return avaliar(self.gravar if pedido is None else pedido, **argumentos)

    def test_leitura_local_sem_efeito(self):
        self.assertEqual(avaliar(self.ler, "principal", "desktop-teste", 100), "permitir")

    def test_host_esquema_e_destino(self):
        for alteracao in ({"id": ""}, {"host": "outro"}, {"recurso": "../registro"},
                          {"acao": "desconhecida"}, {"recurso": []}, {"aprovado": True}, {"sha256": "x"}):
            with self.subTest(alteracao=alteracao):
                self.assertEqual(avaliar(dict(self.ler, **alteracao), "principal", "desktop-teste", 100), "negar")
        self.assertEqual(avaliar({"id": "caso-1"}, "principal", "desktop-teste", 100), "negar")

    def test_leitura_entre_projetos(self):
        pedido = dict(self.ler, host="dell-teste")
        escopo = Escopo(projeto_ativo="principal", projeto_do_recurso="dell", **pedido)
        concessao = Concessao(escopo, 101, entre_projetos=True)
        for permissao in (None, replace(concessao, entre_projetos=False),
                          replace(concessao, escopo=replace(escopo, id="outra"))):
            self.assertEqual(avaliar(pedido, "principal", "dell-teste", 100, permissao), "negar")
        self.assertEqual(avaliar(pedido, "principal", "dell-teste", 100, concessao), "permitir")
        self.assertEqual(avaliar(pedido, "principal", "dell-teste", 101, concessao), "negar")

    def test_escopo_da_escrita(self):
        self.assertEqual(self._avaliar_escrita(), "permitir")
        for alteracao in ({"concessao": None}, {"agora": 101},
                          {"concessao": replace(self.consentimento, efeito_confirmado=False)},
                          {"pedido": dict(self.gravar, sha256="b" * 64)}, {"pedido": dict(self.gravar, sha256="")},
                          {"pedido": dict(self.gravar, id="outro")}, {"host_autenticado": "dell-teste"}):
            with self.subTest(alteracao=alteracao):
                self.assertEqual(self._avaliar_escrita(**alteracao), "negar")

    def test_backup_fora_do_caminho_de_escrita(self):
        pedido = dict(self.gravar, recurso="backup-inicial")
        escopo = replace(self.escrita, recurso="backup-inicial")
        resultado = self._avaliar_escrita(pedido, concessao=replace(self.consentimento, escopo=escopo),
                                        efeito=replace(self.reserva, escopo=escopo))
        self.assertEqual(resultado, "negar")

    def test_recibo_e_reconciliacao(self):
        for efeito in (None, replace(self.reserva, estado="recibo_perdido"),
                       replace(self.reserva, escopo=replace(self.escrita, id="outro")),
                       replace(self.reserva, estado="valor_desconhecido")):
            self.assertEqual(self._avaliar_escrita(efeito=efeito), "reconciliar")
        aplicado = replace(self.reserva, estado="aplicado")
        self.assertEqual(self._avaliar_escrita(efeito=aplicado), "ja_aplicado")
        ausente = replace(self.reserva, estado="ausencia_verificada_com_reserva")
        self.assertEqual(self._avaliar_escrita(efeito=ausente), "permitir")


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        sys.exit("Uso: python3 testar_guardrails.py [--check]")
    unittest.main(argv=[sys.argv[0]], verbosity=2)
