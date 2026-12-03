"""Casos sintéticos de entrada para a reconciliação do inventário Windows."""

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from uuid import uuid4

from reconciliar_inventario import ler_recibo, reconciliar


def medida(valor=None, estado="observado"):
    return {"estado": estado, "origem": "fixture", "valor": valor, "motivo": ""}


def amostra():
    identidade = {
        "solicitacao": str(uuid4()), "identidade": "a" * 64, "sistema": "Windows",
        "versao_executor": "1.0.0", "modo": "Identidade", "inventario": None,
        "utc": "2026-12-03T01:02:03.0000001Z",
    }
    inventario = dict(identidade, modo="Inventario", solicitacao=str(uuid4()),
                      utc="2026-12-03T01:02:03.0000002+00:00")
    gib = 1024 ** 3
    inventario["inventario"] = {
        "windows": medida({"edicao": "Microsoft Windows 11", "versao": "10.0.26100",
                           "build": "26100", "arquitetura": "64-bit"}),
        "cpu": medida([{"modelo": "Intel(R) Core(TM) i5-9600K", "nucleos": 6, "logicos": 6}]),
        "ram": medida({"total_bytes": 32 * gib, "livre_bytes": 21 * gib}),
        "gpu": {"adaptadores": medida([{"modelo": "NVIDIA GeForce RTX 4060 Ti", "driver": "32.0.15.1088"}]),
                "vram_nvidia": medida(None, "nao_observado")},
        "volume_c": medida({"capacidade_bytes": 512 * gib, "livre_bytes": 58 * gib}),
        "componentes": {"raiz_ia": medida({"presente": True}), "raiz_programas": medida(None, "indisponivel"),
                        "locais_do_projeto": {"ESTADO.json": medida({"tamanho_bytes": 1})},
                        "processos": {nome: medida({"instancias": 0})
                                     for nome in ("bionic_lm_studio", "hermes", "sunshine", "tailscale")}},
    }
    return identidade, inventario


class Reconciliacao(unittest.TestCase):
    def setUp(self):
        self.w01, self.w02 = amostra()

    def test_par_consistente_e_relatorio_minimo(self):
        resultado = reconciliar(self.w01, self.w02)
        self.assertEqual(resultado["vinculo"], "par_consistente_origem_pendente")
        self.assertEqual(resultado["hardware"]["cpu"]["resultado"], "compativel_com_relato")
        self.assertEqual(resultado["hardware"]["ram"]["medicao"]["livre_gib"], 21)
        self.assertEqual(resultado["hardware"]["volume_c"]["medicao"]["livre_gib"], 58)
        self.assertEqual(resultado["marcadores"]["ESTADO.json"], "observado")
        self.assertNotIn(self.w01["identidade"], json.dumps(resultado))
        self.assertNotIn(self.w02["solicitacao"], json.dumps(resultado))

    def test_preserva_divergencia_e_medida_ausente(self):
        i = self.w02["inventario"]
        i["cpu"]["valor"][0]["modelo"] = "Processador fictício diferente"
        i["ram"] = medida(None, "indisponivel")
        resultado = reconciliar(self.w01, self.w02)["hardware"]
        self.assertEqual(resultado["cpu"]["resultado"], "diferenca_a_conferir")
        self.assertEqual(resultado["ram"]["resultado"], "sem_medicao")
        self.assertIsNone(resultado["vram_nvidia"]["medicoes"])

    def test_recusa_identidade_id_troca_de_modo_e_ordem(self):
        for mudanca in ({"identidade": "b" * 64}, {"solicitacao": self.w01["solicitacao"]},
                        {"utc": "2026-12-03T01:02:03.0000000Z"}, {"utc": "2026-02-31T00:00:00Z"},
                        {"modo": "Identidade"}, {"versao_executor": "99.0.0"}):
            with self.subTest(campo=next(iter(mudanca))), self.assertRaises(ValueError):
                reconciliar(self.w01, dict(self.w02, **mudanca))

    def test_referencia_independente(self):
        referencia = dict(self.w01, solicitacao=str(uuid4()))
        self.assertEqual(reconciliar(self.w01, self.w02, referencia)["vinculo"],
                         "identidade_confere_com_referencia_privada")
        with self.assertRaises(ValueError):
            reconciliar(self.w01, self.w02, dict(referencia, identidade="b" * 64))

    def test_recusa_medicao_malformada(self):
        dados = copy.deepcopy(self.w02)
        dados["inventario"]["volume_c"]["valor"]["livre_bytes"] = -1
        with self.assertRaises(ValueError):
            reconciliar(self.w01, dados)
        dados["inventario"]["volume_c"] = medida(None, "observado")
        with self.assertRaises(ValueError):
            reconciliar(self.w01, dados)

    def test_arquivo_com_bom_e_chave_duplicada(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "recibo.json"
            caminho.write_text(json.dumps(self.w01), encoding="utf-8-sig")
            self.assertEqual(ler_recibo(caminho), self.w01)
            caminho.write_text('{"modo":"Identidade","modo":"Inventario"}', encoding="utf-8")
            with self.assertRaises(ValueError):
                ler_recibo(caminho)


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        sys.exit("Uso: python3 testar_reconciliacao.py [--check]")
    unittest.main(argv=sys.argv[:1], verbosity=2)
