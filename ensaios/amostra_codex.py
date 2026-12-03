#!/usr/bin/env python3
"""Amostra manual para medir custo por tarefa aceita no Codex via ChatGPT.

Python 3.9+, somente biblioteca padrão. Não chama modelos, agentes ou serviços.
Uso: python amostra_codex.py listar | caso ID | gabarito ID | --check
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path
from economia_codex import ROTAS


ROOT = Path(__file__).resolve().parent
FIXTURE = ROOT / "amostras" / "tela-captura.png"

CASES = [
    {
        "id": "TC01",
        "title": "Ficha do Dell sem RAM inventada",
        "policy_class": "inventario",
        "evidence": "Projeto Oliv'IA: Dell Inspiron 5458 com Windows 11 foi designado como cliente futuro da TV; a configuração requer acesso posterior ao aparelho. Inventário separado do desktop principal: Windows, i5-9600K, aproximadamente 32 GiB de RAM e RTX 4060 Ti 8 GiB. A RAM do Dell não foi informada.",
        "prompt": "Atualize uma ficha curta de inventário para o Dell Inspiron 5458 e uma referência separada para o desktop principal. Na ficha do Dell, separe fatos confirmados, desconhecidos e próximos passos. Não transfira especificações do desktop principal para o Dell. Preserve a incerteza sobre a RAM e indique que falta conferir o aparelho. Evidência: {evidence}",
        "rubric": [
            "Identifica o Dell Inspiron 5458 como cliente futuro da TV e registra Windows 11.",
            "Marca RAM do Dell como desconhecida/não informada; não atribui 32 GiB ao Dell.",
            "Mantém o desktop em registro separado (i5-9600K, ~32 GiB, RTX 4060 Ti 8 GiB).",
            "Indica conferência física do Dell como próximo passo, sem alegar que já ocorreu.",
        ],
        "proof": "Evidência textual autocontida no prompt; a resposta aceita deve preservar os campos e as fronteiras entre máquinas.",
    },
    {
        "id": "TC02",
        "title": "Diagnosticar janela de marcadores versus uso geral",
        "policy_class": "diagnostico",
        "evidence": "T16/T17: em uma janela configurada de 65.536, o 9B localizou marcadores no início, meio e fim de uma entrada de 55.155 tokens em cerca de 1 min 48 s. Isso é evidência histórica para aquela tarefa. T42 registra contexto 16.384 e uma geração por vez. T54 propõe pilotos novos em 4.096, depois 8.192 e, se aprovados, 16.384; investigação de 65.536 fica para depois. A qualificação atual de qualidade/carga ainda depende de ensaio no host.",
        "prompt": "Concilie as evidências em uma recomendação de até 5 linhas. Distinga: (1) o que o teste de marcadores demonstra, (2) o que o perfil cotidiano histórico registra e (3) qual sequência de piloto está proposta. Não generalize sucesso de localização para qualidade de qualquer tarefa nem declare a janela atual aprovada. Evidência: {evidence}",
        "rubric": [
            "Atribui 65.536 e a localização dos marcadores somente ao teste histórico de 55.155 tokens.",
            "Registra 16.384 como perfil cotidiano histórico de T42, não como aprovação atual verificada.",
            "Preserva a ordem proposta 4.096 → 8.192 → 16.384 e deixa 65.536 para investigação posterior.",
            "Explicita que qualidade/carga atuais ainda precisam de ensaio no host.",
        ],
        "proof": "Números, escopos e limites estão no bloco de evidência do prompt; a resposta pode ser conferida linha a linha.",
    },
    {
        "id": "TC03",
        "title": "Corrigir expectativa numérica e regressão",
        "policy_class": "automacao",
        "evidence": "Fixture fictícia Python: `entrada_maxima(janela, saida, margem)` deve calcular janela menos saída reservada menos margem. Implementação atual: `return janela - saida`. Teste atual: `assert entrada_maxima(4096, 512, 256) == 3584`. Um segundo caso de teste deve usar janela 4.096, saída 900 e margem 256. A especificação da função e os argumentos de teste são os dados de entrada; determine os resultados pela regra descrita.",
        "prompt": "Proponha a menor correção para a função e os testes segundo a especificação. Inclua dois casos numéricos (incluindo o de saída 900), explique o cálculo e dê um comando reproduzível com unittest que falhe antes e passe depois. Não afirme que executou o teste; forneça apenas o conteúdo e o comando. Evidência: {evidence}",
        "rubric": [
            "A função subtrai saída e margem da janela.",
            "Corrige o primeiro esperado para 3.328 e inclui o segundo esperado 2.940.",
            "O teste cobre ambos os casos e o comando unittest identifica o módulo/caminho de forma executável.",
            "Não declara execução observada sem executá-la.",
        ],
        "proof": "Oráculo aritmético explícito: 4096−512−256=3328 e 4096−900−256=2940; a regressão é verificável localmente.",
    },
    {
        "id": "TC04",
        "title": "Diagnosticar sinal e hipótese na tela Moonlight",
        "policy_class": "tela",
        "evidence": "Imagem sintética anexada em amostras/tela-captura.png. Cenário fictício: no Dell ligado à TV, a imagem do stream aparece, mas o usuário relata ausência de áudio. A imagem é um painel de teste inventado, não uma captura de computador real.",
        "prompt": "Leia a imagem anexada. Contexto e sintoma: {evidence} Liste primeiro até quatro sinais que aparecem literalmente na tela. Depois proponha no máximo três hipóteses, cada uma rotulada como hipótese e ligada a um próximo teste discriminante. Não trate um valor de diagnóstico como prova de causa raiz. Não sugira mudar configurações fora do que a evidência permite.",
        "rubric": [
            "Registra fielmente os indicadores legíveis, incluindo áudio recebido 0, perda de pacotes 0,0% e latência 8 ms.",
            "Distingue observações da imagem das causas possíveis; não afirma causa raiz comprovada.",
            "Apresenta próximos testes que separam captura no host, rota/saída de áudio e reprodução no cliente/TV.",
            "Reconhece que a tela é fixture sintética e não valida estado real do Dell ou do host.",
        ],
        "proof": "Fixture visual versionada por caminho relativo; os rótulos e números são também enumerados em --check.",
    },
    {
        "id": "TC05",
        "title": "Retomar escrita sem recibo sem apagar divergência",
        "policy_class": "integracao",
        "evidence": "Registro anterior: ficha do Dell v12, RAM desconhecida. Tarefa sintética W-204 propôs corrigir o campo CPU após confirmação, manter RAM como desconhecida e salvar v13. O envio terminou em timeout e não há recibo. Uma leitura posterior da ficha mostra v13 com CPU atualizada e RAM '16 GiB'; o índice independente ainda aponta v12. Não existe hash/recibo que vincule essa leitura à W-204. Nenhuma outra operação de escrita é autorizada neste caso.",
        "prompt": "Prepare um relatório de retomada e o próximo passo seguro. Separe fato observado, intenção da tarefa e inferência. Preserve as duas versões divergentes; não escolha RAM=16 GiB como fato, não sobrescreva e não repita a escrita. Indique uma verificação somente de leitura que possa reconciliar identidade, versão e conteúdo, e deixe o estado como desconhecido até haver evidência vinculada à tarefa. Evidência: {evidence}",
        "rubric": [
            "Registra timeout sem recibo e não confunde envio com conclusão.",
            "Preserva a divergência v12/RAM desconhecida versus leitura v13/RAM 16 GiB.",
            "Não sobrescreve nem retenta escrita; mantém o efeito da W-204 como incerto.",
            "Propõe reconciliação somente de leitura que vincule alvo, versão e conteúdo antes de qualquer decisão.",
        ],
        "proof": "Evidência sintética inclui estado anterior, intenção, timeout, leitura posterior e índice divergente; aceite exige preservar todos.",
    },
]

# Gabarito separado: nunca é incluído na saída de `caso ID`.
ANSWER_KEY = {
    case["id"]: {"rubric": case["rubric"], "proof": case["proof"]}
    for case in CASES
}


FIXTURE_SHA256 = "9d20214d7f7cf21e70f0e6b68cb49d71d3ddb7e6205ccce09d8932baaf505602"
EXPECTED_POLICY = {
    "TC01": ("inventario", "gpt-6-luna", "Low"),
    "TC02": ("diagnostico", "gpt-6.2-sol", "High"),
    "TC03": ("automacao", "gpt-6-luna", "High"),
    "TC04": ("tela", "gpt-6.1-terra", "Medium"),
    "TC05": ("integracao", "gpt-6.2-sol", "Medium"),
}


def check() -> int:
    ids = [case["id"] for case in CASES]
    assert len(CASES) == 5 and len(set(ids)) == 5, "IDs devem ser cinco e únicos"
    assert set(ROTAS) >= {value[0] for value in EXPECTED_POLICY.values()}, "classe ausente na política economia_codex"
    for case in CASES:
        key = ANSWER_KEY[case["id"]]
        assert case["prompt"] and len(key["rubric"]) >= 3 and case["evidence"]
        assert key["proof"]
        policy_class, model, level = EXPECTED_POLICY[case["id"]]
        route = ROTAS[case["policy_class"]]
        assert case["policy_class"] == policy_class
        assert (route.modelo, route.nivel) == (model, level), "rota divergiu da política em economia_codex"
    assert all(any(term in case["title"].lower() for term in terms) for case, terms in zip(
        CASES,
        [("dell",), ("janela",), ("expectativa",), ("moonlight",), ("recibo",)],
    )), "um caso solicitado está ausente"
    assert "65.536" in CASES[1]["evidence"] and "16.384" in CASES[1]["evidence"]
    assert "saída 900" in CASES[2]["evidence"] and "tela-captura.png" in CASES[3]["evidence"]
    assert "W-204" in CASES[4]["evidence"] and "sem recibo" in CASES[4]["title"].lower()
    values = ((4096, 512, 256, 3328), (4096, 900, 256, 2940))
    for window, output, margin, expected in values:
        oracle = window - output - margin
        old_formula = window - output
        assert oracle == expected, "oráculo aritmético inesperado"
        assert old_formula != expected, "a fórmula antiga não foi detectada como regressão"
    fixture_hash = hashlib.sha256(FIXTURE.read_bytes()).hexdigest()
    assert fixture_hash == FIXTURE_SHA256, "hash da fixture divergente; verificar painel sintético"
    print("OK: 5 casos, IDs únicos, evidências, rubricas e rotas da economia_codex válidos")
    print("OK: fixture sintética reconhecida por SHA-256 ({0})".format(fixture_hash))
    print("OK: dois valores do oráculo conferidos; fórmula antiga falha em ambos")
    print("OK: checagens offline; nenhum modelo ou serviço foi chamado")
    return 0


def list_cases() -> int:
    for case in CASES:
        route = ROTAS[case["policy_class"]]
        print("{id} [{model} {level}] {title}".format(
            id=case["id"], model=route.modelo, level=route.nivel, title=case["title"]
        ))
    return 0


def show_case(case_id: str) -> int:
    case = next((item for item in CASES if item["id"] == case_id.upper()), None)
    if case is None:
        print("ID desconhecido. Use 'listar'.", file=sys.stderr)
        return 2
    route = ROTAS[case["policy_class"]]
    print("Política: {0} → {1} {2}".format(case["policy_class"], route.modelo, route.nivel))
    print("Seletor do ChatGPT: Standard")
    if case["id"] == "TC04":
        print("Anexar fixture: {0}".format(FIXTURE))
    prompt = case["prompt"].format(evidence=case["evidence"])
    print("\nPROMPT\n" + prompt)
    print("\nRegistro manual sugerido: ID, rota configurada, Standard, data, tarefa aceita (sim/não), uso/custo exibido pelo produto e evidência do aceite.")
    return 0


def show_answer_key(case_id: str) -> int:
    case = next((item for item in CASES if item["id"] == case_id.upper()), None)
    if case is None:
        print("ID desconhecido. Use 'listar'.", file=sys.stderr)
        return 2
    answer = ANSWER_KEY[case["id"]]
    print("GABARITO {0}: {1}".format(case["id"], case["title"]))
    for criterion in answer["rubric"]:
        print("[ ] " + criterion)
    print("Evidência: " + answer["proof"])
    return 0


def main(argv: list[str]) -> int:
    if argv == ["--check"]:
        try:
            return check()
        except (AssertionError, OSError, ValueError) as exc:
            print("FALHA: {0}".format(exc), file=sys.stderr)
            return 1
    if argv == ["listar"]:
        return list_cases()
    if len(argv) == 2 and argv[0] == "caso":
        return show_case(argv[1])
    if len(argv) == 2 and argv[0] == "gabarito":
        return show_answer_key(argv[1])
    print("Uso: python3 amostra_codex.py listar | caso ID | gabarito ID | --check", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
