"""Confronta recibos W01 e W02 com a referência histórica do PC principal."""

import argparse
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from uuid import UUID


VERSAO_COLETOR = "1.0.0"
LIMITE_RECIBO = 128 * 1024
GIB = 1024 ** 3
ESTADOS = {"observado", "nao_observado", "indisponivel"}
RAIZES = ("raiz_ia", "raiz_programas")
MARCADORES = ("Modelos", "Hermes", "Registros", "README.md", "ECOSSISTEMA.md", "ESTADO.json")
PROGRAMAS = ("bionic_lm_studio", "hermes", "sunshine", "tailscale")


def exigir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def objeto(items):
    dados = dict(items)
    exigir(len(dados) == len(items), "O recibo contém um campo repetido.")
    return dados


def ler_recibo(caminho):
    with caminho.open("rb") as arquivo:
        bytes_recebidos = arquivo.read(LIMITE_RECIBO + 1)
    exigir(len(bytes_recebidos) <= LIMITE_RECIBO, "O recibo excede o tamanho esperado.")
    return json.loads(bytes_recebidos.decode("utf-8-sig"), object_pairs_hook=objeto)


def conferir_envelope(recibo, modo):
    exigir(isinstance(recibo, dict), "O recibo deve ser um objeto JSON.")
    exigir(recibo.get("sistema") == "Windows" and recibo.get("modo") == modo,
           f"Esperado recibo Windows no modo {modo}.")
    exigir(recibo.get("versao_executor") == VERSAO_COLETOR, "Versão do coletor sem compatibilidade confirmada.")
    identidade = recibo.get("identidade")
    exigir(isinstance(identidade, str) and re.fullmatch(r"[0-9a-f]{64}", identidade),
           "Identidade pseudônima inválida.")
    pedido = recibo.get("solicitacao")
    exigir(isinstance(pedido, str) and re.fullmatch(r"[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}", pedido)
           and UUID(pedido).int != 0, "ID de solicitação inválido.")
    instante = recibo.get("utc")
    # Windows PowerShell pode emitir sete casas decimais. Mantemos essa precisão
    # para ordenar recibos e normalizamos só para conferir o calendário.
    exigir(isinstance(instante, str) and re.fullmatch(
        r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d(?:\.\d{1,7})?(?:Z|\+00:00)", instante
    ), "Horário UTC do recibo inválido.")
    base = instante.removesuffix("Z").removesuffix("+00:00")
    segundos, _, fracao = base.partition(".")
    try:
        data = datetime.strptime(segundos, "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)
    except ValueError:
        raise ValueError("Horário UTC do recibo inválido.") from None
    if modo == "Identidade":
        exigir("inventario" in recibo and recibo["inventario"] is None,
               "O recibo de identidade contém um inventário inesperado.")
    return data, fracao.ljust(7, "0")


def grupo(dados, nome):
    valor = dados.get(nome)
    exigir(isinstance(valor, dict), f"Grupo {nome} ausente ou inválido.")
    return valor


def registro(dados, nome):
    item = grupo(dados, nome)
    estado = item.get("estado")
    exigir(isinstance(estado, str) and estado in ESTADOS and "valor" in item,
           f"Registro {nome} inválido.")
    exigir((item["valor"] is not None) == (estado == "observado"),
           f"Estado e valor divergem em {nome}.")
    return item


def medir_memoria(dados, chave_total, unidade):
    exigir(isinstance(dados, dict), f"Medição em {unidade} inválida.")
    tamanho = dados.get(chave_total)
    livre = dados.get("livre_bytes")
    exigir(type(tamanho) is int and tamanho > 0 and
           (livre is None or (type(livre) is int and 0 <= livre <= tamanho)),
           f"Tamanho ou espaço livre em {unidade} inválido.")
    return {"total_gib": round(tamanho / GIB, 2),
            "livre_gib": round(livre / GIB, 2) if livre is not None else None}


def nome_tecnico(texto):
    exigir(isinstance(texto, str) and 0 < len(texto) <= 160 and texto.strip() and texto.isprintable(),
           "Nome técnico inválido no inventário.")
    return texto.strip()


def observar_hardware(inventario):
    cpu = registro(inventario, "cpu")["valor"]
    if cpu is not None:
        exigir(isinstance(cpu, list) and cpu and all(isinstance(c, dict) for c in cpu),
               "A lista de processadores do recibo é inválida.")
        processadores = [nome_tecnico(c.get("modelo")) for c in cpu]
        cpu_confere = len(cpu) == 1 and bool(re.search(r"\bi5-9600K\b", processadores[0], re.I)) and cpu[0].get("nucleos") == 6
    else:
        processadores, cpu_confere = None, None

    gpu = grupo(inventario, "gpu")
    dispositivos = registro(gpu, "adaptadores")["valor"]
    if dispositivos is not None:
        exigir(isinstance(dispositivos, list) and dispositivos and all(isinstance(d, dict) for d in dispositivos),
               "A lista de adaptadores de vídeo do recibo é inválida.")
        placas = [{"modelo": nome_tecnico(d.get("modelo")),
                   "driver": nome_tecnico(d["driver"]) if d.get("driver") else None}
                  for d in dispositivos]
        gpu_confere = any(re.search(r"\bRTX\s+4060\s+Ti\b", d["modelo"], re.I) for d in placas)
    else:
        placas, gpu_confere = None, None

    ram = registro(inventario, "ram")["valor"]
    ram_medida = medir_memoria(ram, "total_bytes", "RAM") if ram is not None else None
    ram_confere = 30 <= ram_medida["total_gib"] <= 33 if ram_medida is not None else None
    disco = registro(inventario, "volume_c")["valor"]
    volume_medido = medir_memoria(disco, "capacidade_bytes", "volume C:") if disco is not None else None
    leitura_vram = registro(gpu, "vram_nvidia")
    vram = leitura_vram["valor"]
    if vram is not None:
        exigir(isinstance(vram, list) and vram, "A lista de memória NVIDIA é inválida.")
        for medida in vram:
            exigir(isinstance(medida, dict) and type(medida.get("indice")) is int
                   and type(medida.get("vram_total_mib")) is int and type(medida.get("vram_livre_mib")) is int
                   and 0 <= medida["vram_livre_mib"] <= medida["vram_total_mib"],
                   "Uma medição de memória NVIDIA é inválida.")
        vram = [{k: medida[k] for k in ("indice", "vram_total_mib", "vram_livre_mib")} for medida in vram]
    return {
        "cpu": comparar("Intel Core i5-9600K, 6 núcleos", processadores, cpu_confere),
        "ram": comparar("aproximadamente 32 GiB no histórico", ram_medida, ram_confere),
        "gpu": comparar("GeForce RTX 4060 Ti no histórico", placas, gpu_confere),
        "vram_nvidia": {"estado": leitura_vram["estado"], "medicoes": vram,
                        "nota": "Os índices do nvidia-smi e os adaptadores do Windows exigem atribuição no host."},
        "volume_c": {"medicao": volume_medido, "referencia": "Volume lógico consultado no instante de W02"},
    }


def comparar(referencia, medicao, confere):
    resultado = "sem_medicao" if confere is None else (
        "compativel_com_relato" if confere else "diferenca_a_conferir"
    )
    return {"referencia": referencia, "medicao": medicao, "resultado": resultado}


def reconciliar(w01, w02, referencia=None):
    inicio = conferir_envelope(w01, "Identidade")
    fim = conferir_envelope(w02, "Inventario")
    exigir(w01["identidade"] == w02["identidade"], "Os recibos têm identidades diferentes.")
    exigir(w01["solicitacao"] != w02["solicitacao"], "W01 e W02 reutilizam o mesmo ID.")
    exigir(fim >= inicio, "O inventário é anterior à identificação.")
    if referencia is not None:
        conferir_envelope(referencia, "Identidade")
        exigir(w01["identidade"] == referencia["identidade"], "A identidade diverge da referência privada.")
        exigir(referencia["solicitacao"] not in (w01["solicitacao"], w02["solicitacao"]),
               "Use uma referência privada de outra coleta.")

    inventario = grupo(w02, "inventario")
    so = registro(inventario, "windows")["valor"]
    versao = None
    if so is not None:
        exigir(isinstance(so, dict), "A medição da versão Windows é inválida.")
        versao = {k: nome_tecnico(so.get(k)) for k in ("edicao", "versao", "build", "arquitetura")}
    componentes = grupo(inventario, "componentes")
    locais = grupo(componentes, "locais_do_projeto")
    processos = grupo(componentes, "processos")
    contagens = {}
    for nome in PROGRAMAS:
        item = registro(processos, nome)
        valor = item["valor"]
        quantidade = valor.get("instancias") if isinstance(valor, dict) else None
        if item["estado"] == "observado":
            exigir(type(quantidade) is int and quantidade >= 0, "Uma contagem de processos é inválida.")
        contagens[nome] = quantidade

    return {
        "etapa": "E23",
        "data_utc_w02": w02["utc"],
        "versao_do_coletor": VERSAO_COLETOR,
        "vinculo": "identidade_confere_com_referencia_privada" if referencia is not None else "par_consistente_origem_pendente",
        "windows": versao,
        "hardware": observar_hardware(inventario),
        "marcadores": {
            **{nome: registro(componentes, nome)["estado"] for nome in RAIZES},
            **{nome: registro(locais, nome)["estado"] if nome in locais else "nao_observado"
               for nome in MARCADORES},
        },
        "instancias_por_nome_de_processo": contagens,
        "pendencia_e23": "Atribuir atalho, controlador, versões do motor e Hermes, pesos e catálogo aos consumidores ativos no host.",
    }


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("identidade", type=Path, help="recibo W01 em JSON")
    p.add_argument("inventario", type=Path, help="recibo W02 em JSON")
    p.add_argument("--referencia-w01", type=Path,
                   help="recibo privado de identidade já vinculado ao PC principal por canal confiável")
    args = p.parse_args(argv)
    try:
        w01 = ler_recibo(args.identidade)
        w02 = ler_recibo(args.inventario)
        referencia = None
        if args.referencia_w01:
            referencia = ler_recibo(args.referencia_w01)
            exigir(isinstance(referencia, dict), "A referência W01 deve conter o recibo de identidade.")
        relatorio = reconciliar(w01, w02, referencia)
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        p.exit(1, "E23 pendente. Falha ao ler um dos recibos JSON. Confira os arquivos do coletor.\n")
    except ValueError as erro:
        p.exit(1, f"E23 pendente. {erro}\n")
    print(json.dumps(relatorio, ensure_ascii=True, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
