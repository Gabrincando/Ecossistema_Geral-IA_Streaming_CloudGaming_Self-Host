#!/usr/bin/env python3
"""Rotas recomendadas e estimativa local de créditos para o projeto Oliv’IA.

Este utilitário só apresenta uma recomendação ou faz contas locais. Ele não
despacha ações e não altera o modelo ou a conta em uso.
"""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Dict, Optional, Sequence, Tuple


@dataclass(frozen=True)
class Rota:
    descricao: str
    modelo: Optional[str] = None
    nivel: Optional[str] = None


ROTAS: Dict[str, Rota] = {
    "verificacao": Rota("script local"),
    "inventario": Rota("Luna", "gpt-6-luna", "Low"),
    "ficha": Rota("Luna", "gpt-6-luna", "High"),
    "automacao": Rota("Luna", "gpt-6-luna", "High"),
    "rotina": Rota("script local"),
    "tela": Rota("Terra", "gpt-6.1-terra", "Medium"),
    "integracao": Rota("Sol", "gpt-6.2-sol", "Medium"),
    "diagnostico": Rota("Sol", "gpt-6.2-sol", "High"),
    "excecao": Rota("Astra", "gpt-6.2-astra", "Medium"),
}

# Créditos Standard por milhão de tokens novos, em cache e de saída.
# Tabela informada para 2026-12-02.
PRECOS: Dict[str, Tuple[Decimal, Decimal, Decimal]] = {
    "gpt-6-luna": (Decimal("2.5"), Decimal("0.25"), Decimal("12.5")),
    "gpt-6.1-terra": (Decimal("25"), Decimal("1.25"), Decimal("125")),
    "gpt-6.2-sol": (Decimal("50"), Decimal("2.5"), Decimal("250")),
    "gpt-6.2-astra": (Decimal("200"), Decimal("10"), Decimal("1000")),
}

PRE_REQUISITO = {
    "acesso": "conferir autenticação e autorização para a operação",
    "rede": "restabelecer a conexão e conferir o transporte",
    "fonte": "obter a fonte pertinente dentro do escopo autorizado",
    "host": "confirmar disponibilidade e identidade do destino",
}


def fmt(valor: Decimal) -> str:
    """Formata Decimal sem zeros finais desnecessários."""
    texto = format(valor, "f")
    if "." in texto:
        texto = texto.rstrip("0").rstrip(".")
    return texto or "0"


def contar_tokens(valor: str) -> int:
    """Lê uma contagem inteira não negativa sem aceitar notação fracionária."""
    try:
        numero = Decimal(valor)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError("informe uma contagem inteira não negativa") from exc
    if not numero.is_finite() or numero < 0 or numero != numero.to_integral_value():
        raise argparse.ArgumentTypeError("informe uma contagem inteira não negativa")
    return int(numero)


def estimar(model_id: str, entrada_nova: int, entrada_cache: int, saida: int) -> Tuple[Decimal, Decimal, Decimal, Decimal]:
    """Calcula créditos. Entrada nova e cache são categorias separadas."""
    novos, cache, saida_por_milhao = PRECOS[model_id]
    escala = Decimal(1_000_000)
    custo_novos = Decimal(entrada_nova) * novos / escala
    custo_cache = Decimal(entrada_cache) * cache / escala
    custo_saida = Decimal(saida) * saida_por_milhao / escala
    return custo_novos, custo_cache, custo_saida, custo_novos + custo_cache + custo_saida


def exibir_rota(classe: str, interpretar: bool, bloqueio: Optional[str]) -> None:
    if bloqueio:
        print(f"Despacho suspenso por falta de {bloqueio}. Antes de retomar, "
              f"{PRE_REQUISITO[bloqueio]}.")
        return
    rota = ROTAS[classe]
    if rota.modelo is None:
        print("Executar o script local.")
        if not interpretar:
            return
        print("Para interpretar a saída:")
        rota = ROTAS["inventario"]
    if classe == "excecao":
        print("Usar se a decisão continuar inconclusiva após Sol e o custo do erro justificar a revisão.")
    print(f"Modelo recomendado: {rota.modelo} · {rota.nivel} · Standard")
    nivel = rota.nivel.lower()
    print(f"codex -m {rota.modelo} -c 'model_reasoning_effort=\"{nivel}\"' "
          f"-c 'plan_mode_reasoning_effort=\"{nivel}\"' -c 'service_tier=\"default\"'")


CABECALHO_REGISTRO = (
    "tarefa", "classe", "modelo", "esforco", "velocidade", "tentativa",
    "resultado", "creditos_observados", "correcao_humana", "evidencia",
)
RESULTADOS = {"aceita", "reprovada", "bloqueada", "pendente"}


@dataclass
class LinhaTentativa:
    tarefa: str
    classe: str
    modelo: str
    esforco: str
    velocidade: str
    tentativa: int
    resultado: str
    creditos: Optional[Decimal]
    correcao: str
    evidencia: str


def ler_registro(caminho: Path) -> Dict[str, list]:
    """Carrega tentativas e valida o contrato antes de calcular agregados."""
    por_tarefa: Dict[str, list] = {}
    tentativas_vistas = set()
    with caminho.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        if tuple(leitor.fieldnames or ()) != CABECALHO_REGISTRO:
            raise ValueError("cabecalho CSV invalido; esperado: " + ",".join(CABECALHO_REGISTRO))
        for numero_linha, registro in enumerate(leitor, start=2):
            if None in registro or any(valor is None for valor in registro.values()):
                raise ValueError(f"linha {numero_linha}: numero de campos incorreto")
            tarefa = registro["tarefa"].strip()
            resultado = registro["resultado"].strip()
            if not tarefa:
                raise ValueError(f"linha {numero_linha}: tarefa vazia")
            if resultado not in RESULTADOS:
                raise ValueError(f"linha {numero_linha}: resultado invalido: {resultado}")
            try:
                tentativa = int(registro["tentativa"])
            except ValueError as exc:
                raise ValueError(f"linha {numero_linha}: tentativa deve ser inteiro nao negativo") from exc
            if tentativa < 0:
                raise ValueError(f"linha {numero_linha}: tentativa deve ser inteiro nao negativo")
            texto_creditos = registro["creditos_observados"].strip()
            if texto_creditos:
                try:
                    creditos = Decimal(texto_creditos)
                except InvalidOperation as exc:
                    raise ValueError(f"linha {numero_linha}: creditos_observados invalido") from exc
                if not creditos.is_finite() or creditos < 0:
                    raise ValueError(f"linha {numero_linha}: creditos_observados deve ser nao negativo")
            else:
                creditos = None
            if resultado == "pendente" and creditos is not None and creditos > 0:
                raise ValueError(f"linha {numero_linha}: resultado pendente nao pode informar creditos positivos")

            # tentativa=0, pendente e crédito zero representa apenas a linha
            # histórica de planejamento; não é chamada nem custo. Aceita-se
            # esse marcador ao lado de tentativas reais futuras da tarefa.
            placeholder = resultado == "pendente" and tentativa == 0
            if tentativa == 0 and not placeholder:
                raise ValueError(f"linha {numero_linha}: tentativa 0 so pode ser pendente")
            if placeholder and (creditos not in (None, Decimal(0)) or registro["correcao_humana"].strip()):
                raise ValueError(f"linha {numero_linha}: pendente de tentativa 0 nao pode registrar consumo/correcao")
            if resultado == "pendente" and tentativa != 0:
                raise ValueError(f"linha {numero_linha}: use tentativa 0 enquanto a tarefa estiver pendente")
            chave = (tarefa, tentativa)
            if chave in tentativas_vistas:
                raise ValueError(f"linha {numero_linha}: tentativa duplicada {tarefa}/{tentativa}")
            tentativas_vistas.add(chave)

            linha = LinhaTentativa(
                tarefa=tarefa, classe=registro["classe"].strip(), modelo=registro["modelo"].strip(),
                esforco=registro["esforco"].strip(), velocidade=registro["velocidade"].strip(),
                tentativa=tentativa, resultado=resultado, creditos=creditos,
                correcao=registro["correcao_humana"].strip(), evidencia=registro["evidencia"].strip(),
            )
            por_tarefa.setdefault(tarefa, []).append(linha)
    return por_tarefa


def calcular_resumo(tarefas: Dict[str, list]) -> dict:
    """Mede toda a campanha, incluindo tentativas de tarefas que não chegaram ao aceite."""
    reais = [linha for linhas in tarefas.values() for linha in linhas if linha.tentativa > 0]
    aceites = len({linha.tarefa for linha in reais if linha.resultado == "aceita"})
    valores = [linha.creditos for linha in reais if linha.creditos is not None]
    subtotal = sum(valores, Decimal(0))
    sem_medicao = len(reais) - len(valores)
    return {
        "aceites_distintos": aceites,
        "tentativas_reais": len(reais),
        "pendentes": sum(all(linha.tentativa == 0 for linha in linhas) for linhas in tarefas.values()),
        "custos_desconhecidos": sem_medicao,
        "observados_campanha": subtotal if valores else None,
        "media_campanha": subtotal / aceites if aceites and not sem_medicao else None,
    }


def resumir_registro(caminho: Path, classe: Optional[str]) -> None:
    tarefas = ler_registro(caminho)
    if classe:
        # Filtrar a tarefa inteira mantém o custo das correções e de mudanças de modelo.
        tarefas = {tarefa: linhas for tarefa, linhas in tarefas.items()
                   if min(linhas, key=lambda linha: linha.tentativa).classe == classe}
    resumo = calcular_resumo(tarefas)
    print(f"Tarefas aceitas: {resumo['aceites_distintos']} de {len(tarefas)}. "
          f"Pendentes de primeira tentativa: {resumo['pendentes']}.")
    print(f"Tentativas realizadas: {resumo['tentativas_reais']}. "
          f"Sem consumo informado: {resumo['custos_desconhecidos']}.")
    subtotal = resumo["observados_campanha"]
    valor = fmt(subtotal) if subtotal is not None else "indisponível"
    print(f"Soma dos créditos informados: {valor}.")
    media = resumo["media_campanha"]
    if media is None:
        print("Custo por tarefa aceita indeterminado. É preciso um aceite e medição em cada tentativa realizada.")
    else:
        print(f"Custo da campanha por tarefa aceita: {fmt(media)} créditos.")


def executar_check() -> bool:
    """Verificações internas determinísticas, sem dependências externas."""
    assert set(ROTAS) == {
        "verificacao", "inventario", "ficha", "automacao", "rotina",
        "tela", "integracao", "diagnostico", "excecao",
    }
    assert ROTAS["verificacao"].modelo is None
    assert ROTAS["inventario"].modelo == "gpt-6-luna" and ROTAS["inventario"].nivel == "Low"
    assert ROTAS["ficha"].nivel == ROTAS["automacao"].nivel == "High"
    assert ROTAS["rotina"].modelo is None
    assert ROTAS["tela"].modelo == "gpt-6.1-terra" and ROTAS["tela"].nivel == "Medium"
    assert ROTAS["integracao"].modelo == "gpt-6.2-sol" and ROTAS["integracao"].nivel == "Medium"
    assert ROTAS["diagnostico"].nivel == "High"
    assert ROTAS["excecao"].modelo == "gpt-6.2-astra" and ROTAS["excecao"].nivel == "Medium"
    assert set(PRE_REQUISITO) == {"acesso", "rede", "fonte", "host"}

    for model_id, (novo, cache, saida) in PRECOS.items():
        # Um milhão de tokens em cada classe rende exatamente a soma da tabela.
        assert estimar(model_id, 1_000_000, 1_000_000, 1_000_000) == (
            novo, cache, saida, novo + cache + saida
        )
    # Exemplos mistos deixam explícito que cache é contado à tarifa de cache,
    # sem somá-lo novamente ao volume de entrada nova.
    assert estimar("gpt-6-luna", 1_000_000, 2_000_000, 1_000_000) == (
        Decimal("2.5"), Decimal("0.5"), Decimal("12.5"), Decimal("15.5")
    )
    assert estimar("gpt-6.2-sol", 400_000, 600_000, 200_000) == (
        Decimal("20"), Decimal("1.5"), Decimal("50"), Decimal("71.5")
    )
    for invalido in ("-1", "1.2", "NaN", "Infinity"):
        try:
            contar_tokens(invalido)
        except argparse.ArgumentTypeError:
            pass
        else:
            raise AssertionError(f"contagem inválida aceita: {invalido}")

    # Uma linha pendente de planejamento não conta; o custo da tentativa
    # reprovada entra no custo da tarefa que foi aceita após retrabalho.
    simulacao = {
        "TC-check": [
            LinhaTentativa("TC-check", "inventario", "gpt-6-luna", "Low", "Standard", 0,
                           "pendente", Decimal(0), "", "marcador"),
            LinhaTentativa("TC-check", "inventario", "gpt-6-luna", "Low", "Standard", 1,
                           "reprovada", Decimal("0.5"), "", "tentativa inicial"),
            LinhaTentativa("TC-check", "inventario", "gpt-6-luna", "Low", "Standard", 2,
                           "aceita", Decimal(0), "", "retentativa aceita"),
        ],
    }
    resumo_retrabalho = calcular_resumo(simulacao)
    assert resumo_retrabalho["aceites_distintos"] == 1
    assert resumo_retrabalho["tentativas_reais"] == 2 and resumo_retrabalho["pendentes"] == 0
    assert resumo_retrabalho["observados_campanha"] == Decimal("0.5")
    assert resumo_retrabalho["media_campanha"] == Decimal("0.5")
    # Zero explícito é conhecido; célula vazia é desconhecida e impede média
    # completa, embora o subtotal observado continue visível.
    simulacao["TC-check"].append(
        LinhaTentativa("TC-check", "inventario", "gpt-6-luna", "Low", "Standard", 3,
                       "aceita", None, "", "custo ausente")
    )
    resumo_ausente = calcular_resumo(simulacao)
    assert resumo_ausente["observados_campanha"] == Decimal("0.5")
    assert resumo_ausente["custos_desconhecidos"] == 1 and resumo_ausente["media_campanha"] is None
    assert calcular_resumo({})["media_campanha"] is None

    # A tentativa de tarefa abandonada também pertence ao total da campanha.
    campanha = {
        "abandonada": [LinhaTentativa("abandonada", "diagnostico", "gpt-6.2-sol", "High", "Standard", 1,
                                       "reprovada", Decimal("2"), "", "sem aceite")],
        "aceita": [LinhaTentativa("aceita", "inventario", "gpt-6-luna", "Low", "Standard", 1,
                                  "aceita", Decimal("1"), "", "aceite")],
    }
    resumo_campanha = calcular_resumo(campanha)
    assert resumo_campanha["observados_campanha"] == Decimal("3")
    assert resumo_campanha["aceites_distintos"] == 1
    assert resumo_campanha["media_campanha"] == Decimal("3")
    campanha["bloqueio"] = [LinhaTentativa("bloqueio", "inventario", "gpt-6-luna", "Low", "Standard", 1,
                                          "bloqueada", None, "", "custo desconhecido")]
    resumo_bloqueado = calcular_resumo(campanha)
    assert resumo_bloqueado["observados_campanha"] == Decimal("3")
    assert resumo_bloqueado["media_campanha"] is None

    print("OK: rotas, bloqueios, contagens, retrabalho, campanha e dados ausentes verificados.")
    return True


def criar_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Recomenda rotas e estima créditos localmente; não executa ações nem altera modelo/conta."
    )
    comandos = parser.add_subparsers(dest="comando", required=True)

    rota = comandos.add_parser("rota", help="mostrar a rota recomendada para uma classe")
    rota.add_argument("classe", choices=tuple(ROTAS))
    rota.add_argument("--interpretar", action="store_true", help="interpretar o resultado de rotina ou verificacao com Luna Low")
    rota.add_argument(
        "--bloqueio", choices=tuple(PRE_REQUISITO),
        help="marcar falta de acesso, rede, fonte ou host; orienta a resolver o pré-requisito",
    )

    custo = comandos.add_parser("estimar", help="estimar créditos Standard por volume de tokens")
    custo.add_argument("model_id", choices=tuple(PRECOS))
    custo.add_argument("--entrada-nova", required=True, type=contar_tokens, metavar="N")
    custo.add_argument("--entrada-cache", required=True, type=contar_tokens, metavar="N")
    custo.add_argument("--saida", required=True, type=contar_tokens, metavar="N")

    resumo = comandos.add_parser("resumir", help="resumir custos observados por tarefa aceita de um CSV")
    resumo.add_argument("arquivo_csv", type=Path, metavar="arquivo.csv")
    resumo.add_argument("--classe", choices=tuple(ROTAS), help="selecionar tarefas pela classe inicial, com todo o retrabalho")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    argumentos = list(sys.argv[1:] if argv is None else argv)
    if argumentos == ["--check"]:
        executar_check()
        return 0
    parser = criar_parser()
    args = parser.parse_args(argumentos)
    if args.comando == "rota":
        exibir_rota(args.classe, args.interpretar, args.bloqueio)
        return 0
    if args.comando == "resumir":
        try:
            resumir_registro(args.arquivo_csv, args.classe)
        except (OSError, ValueError) as exc:
            parser.error(str(exc))
        return 0

    custo_novos, custo_cache, custo_saida, total = estimar(
        args.model_id, args.entrada_nova, args.entrada_cache, args.saida
    )
    print(f"Estimativa Standard para {args.model_id} (tabela de 2026-12-02):")
    print(f"  entrada nova: {args.entrada_nova} tokens = {fmt(custo_novos)} créditos")
    print(f"  entrada em cache: {args.entrada_cache} tokens = {fmt(custo_cache)} créditos")
    print(f"  saída: {args.saida} tokens = {fmt(custo_saida)} créditos")
    print(f"  total estimado: {fmt(total)} créditos")
    print("  Entrada nova e entrada em cache são cobradas separadamente; cache não é duplicado.")
    print("  Estimativa local: nenhuma ação é despachada e nenhum modelo ou conta é alterado.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
