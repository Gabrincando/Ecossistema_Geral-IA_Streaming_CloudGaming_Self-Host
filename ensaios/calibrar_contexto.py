"""Ensaio sintético do orçamento de contexto e do escopo de evidências.

Execute: python3 calibrar_contexto.py --check
Não acessa modelos, Windows, arquivos de conversas, rede ou tokenizadores reais.
"""
import argparse
from dataclasses import dataclass, replace
import unittest


class Bloqueado(Exception):
    """Não há pacote autorizado que satisfaça as condições."""


@dataclass(frozen=True)
class Rota:
    modelo: str
    limite_artefato: int
    limite_slot: int
    limite_aprovado: int
    marcador: str
    por_caractere: bool = False

    @property
    def limite(self):
        return min(self.limite_artefato, self.limite_slot, self.limite_aprovado)

    def contar(self, texto):
        # Duas convenções artificiais para tornar a troca de renderizador observável.
        if self.por_caractere:
            return sum(1 for c in texto if not c.isspace())
        return len(texto.split())


@dataclass(frozen=True)
class Escopo:
    projeto: str
    ramo: str


@dataclass(frozen=True)
class Trecho:
    id: str
    origem: Escopo
    texto: str
    obrigatorio: bool = False


@dataclass(frozen=True)
class Permissao:
    origem: Escopo
    destino: Escopo
    trecho_id: str
    expira: int

    def permite(self, trecho, destino, instante):
        return (self.origem == trecho.origem and self.destino == destino
                and self.trecho_id == trecho.id and instante < self.expira)


@dataclass(frozen=True)
class Pacote:
    modelo: str
    texto_renderizado: str
    ids: tuple
    fixo: int
    pedido: int
    evidencia: int
    saida: int
    reserva: int

    @property
    def entrada(self):
        return self.fixo + self.pedido + self.evidencia


def preparar_envio(rota, destino, instrucao, pedido, trechos, permissoes,
                   instante, *, saida=512, piso_saida=512, reserva=256):
    """Renderiza do zero para a rota e verifica a permissão no instante do despacho."""
    if min(rota.limite, piso_saida) <= 0 or reserva < 0 or saida < piso_saida:
        raise Bloqueado("Limite ou orçamento de saída/reserva inválido.")

    fixo = f"{rota.marcador} {instrucao}"
    pergunta = f"PEDIDO {pedido}"
    teto_entrada = rota.limite - saida - reserva
    custo_base = rota.contar(fixo) + rota.contar(pergunta)
    if custo_base > teto_entrada:
        raise Bloqueado("Instruções e pedido excedem o orçamento.")

    # Ordem dos obrigatórios preservada. Nos opcionais, a ordem de entrada é a prioridade.
    partes = [fixo, pergunta]
    usados = []
    custo_evidencia = 0
    for trecho in sorted(trechos, key=lambda item: not item.obrigatorio):
        autorizado = trecho.origem == destino or any(
            regra.permite(trecho, destino, instante) for regra in permissoes
        )
        if not autorizado:
            if trecho.obrigatorio:
                raise Bloqueado("Falta permissão vigente para evidência obrigatória.")
            continue
        bloco = f"FONTE {trecho.id} {trecho.texto}"
        custo = rota.contar(bloco)
        if custo_base + custo_evidencia + custo > teto_entrada:
            if trecho.obrigatorio:
                raise Bloqueado("Evidência obrigatória não cabe com a saída reservada.")
            continue
        partes.append(bloco)
        usados.append(trecho.id)
        custo_evidencia += custo

    pacote = Pacote(rota.modelo, "\n".join(partes), tuple(usados), rota.contar(fixo),
                    rota.contar(pergunta), custo_evidencia, saida, reserva)
    # Guarda final sobre a representação efetivamente produzida.
    entrada_real = rota.contar(pacote.texto_renderizado)
    if entrada_real != pacote.entrada or entrada_real + saida + reserva > rota.limite:
        raise Bloqueado("Orçamento inconsistente após a renderização.")
    return pacote


class Calibracao(unittest.TestCase):
    def setUp(self):
        self.rota = Rota("simulado-A", 8192, 4096, 6144, "A")
        self.destino = Escopo("A", "principal")
        self.outro = Escopo("B", "principal")
        self.irmao = Escopo("A", "revisao")

    def preparar(self, trechos=(), permissoes=(), **mudancas):
        args = dict(rota=self.rota, destino=self.destino, instrucao="base",
                    pedido="resumir", trechos=trechos, permissoes=permissoes,
                    instante=100)
        return preparar_envio(**(args | mudancas))

    def test_4096_exato(self):
        # 2 tokens fixos + 2 de pedido + (2 de moldura + 3322 de conteúdo) = 3328.
        fonte = Trecho("nota", self.destino, "x " * 3322, True)
        extra = Trecho("extra", self.destino, "opcional")
        p = self.preparar([extra, fonte])
        self.assertEqual((p.entrada, p.saida, p.reserva), (3328, 512, 256))
        self.assertEqual(p.entrada + p.saida + p.reserva, self.rota.limite)
        self.assertEqual(p.ids, ("nota",))

    def test_tres_limites_sao_independentes(self):
        for campo in ("limite_artefato", "limite_slot", "limite_aprovado"):
            with self.subTest(campo=campo):
                rota = replace(self.rota, **{campo: 771})
                self.assertEqual(rota.limite, 771)
                with self.assertRaises(Bloqueado):
                    self.preparar(rota=rota)  # 4 + 512 + 256 = 772.

    def test_obrigatorio_um_acima_bloqueia(self):
        fonte = Trecho("nota", self.destino, "x " * 3323, True)
        with self.assertRaisesRegex(Bloqueado, "obrigatória não cabe"):
            self.preparar([fonte])

    def test_pedido_obrigatorio_nao_e_truncado(self):
        with self.assertRaisesRegex(Bloqueado, "pedido excedem"):
            self.preparar(pedido="palavra " * 3326)

    def test_piso_e_reserva(self):
        for params in (dict(saida=511), dict(reserva=-1), dict(piso_saida=0),
                       dict(rota=replace(self.rota, limite_slot=-1))):
            with self.subTest(params=params), self.assertRaises(Bloqueado):
                self.preparar(**params)
        self.assertEqual(self.preparar(saida=640).saida, 640)

    def test_projeto_e_ramo_isolados(self):
        trechos = [Trecho("local", self.destino, "visível"),
                   Trecho("externo", self.outro, "MARCAB"),
                   Trecho("irmao", self.irmao, "MARCARAMO")]
        p = self.preparar(trechos)
        self.assertEqual(p.ids, ("local",))
        self.assertNotIn("MARCAB", p.texto_renderizado)
        self.assertNotIn("MARCARAMO", p.texto_renderizado)

    def test_concessao_escopo_e_expiracao_no_envio(self):
        trecho = Trecho("externo", self.outro, "MARCAB", True)
        regra = Permissao(self.outro, self.destino, trecho.id, 101)
        self.assertEqual(self.preparar([trecho], [regra]).ids, ("externo",))
        for regras, destino, agora in [
            ([], self.destino, 100), ([regra], self.irmao, 100),
            ([regra], self.destino, 101), ([regra], self.destino, 120),
            ([replace(regra, trecho_id="outro")], self.destino, 100),
            ([replace(regra, origem=self.irmao)], self.destino, 100),
        ]:
            with self.subTest(regras=regras, destino=destino, agora=agora):
                with self.assertRaisesRegex(Bloqueado, "permissão"):
                    self.preparar([trecho], regras, destino=destino, instante=agora)

    def test_outro_modelo_renderiza_e_conta_novamente(self):
        fonte = Trecho("nota", self.destino, "explicacao" * 20)
        p1 = self.preparar([fonte])
        rota2 = replace(self.rota, modelo="simulado-B", marcador="MODELOB",
                        limite_aprovado=830, por_caractere=True)
        p2 = self.preparar([fonte], rota=rota2)
        self.assertEqual(p1.ids, ("nota",))
        self.assertEqual(p2.ids, ())
        self.assertEqual(p2.modelo, "simulado-B")
        self.assertTrue(p2.texto_renderizado.startswith("MODELOB "))
        self.assertNotIn("explicacao", p2.texto_renderizado)
        self.assertEqual(p2.entrada, rota2.contar(p2.texto_renderizado))
        with self.assertRaisesRegex(Bloqueado, "obrigatória não cabe"):
            self.preparar([replace(fonte, obrigatorio=True)], rota=rota2)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", required=True, action="store_true",
                        help="executa os cenários sintéticos e devolve 0 se todos passarem")
    parser.parse_args()
    unittest.main(argv=["calibrar_contexto"], verbosity=2)
