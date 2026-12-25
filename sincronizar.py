"""Valida, recebe e publica os arquivos finais da Oliv’IA. Python 3.9+."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit


PROJETO = "Gabrincando/Ecossistema_Geral-IA_Streaming_CloudGaming_Self-Host"
PLANOS_COM_REGISTRO = ("PC-PRINCIPAL.md", "DELL.md", "GUARDRAILS.md")
ARQUIVOS_DA_EDICAO = (*PLANOS_COM_REGISTRO, "REGISTRO.md")
SECOES_MENSAGEM = ("Etapa e objetivo", "Alterações e motivos", "Impacto no ambiente",
                  "Verificação e evidências", "Pendências e próximo passo")
# Os 11 commits das propostas #1–#3 já estavam no GitHub na adoção da regra.
# Identidades exatas preservam as mensagens históricas mesmo em clones de uma só branch.
# A inspeção dos arquivos de cada revisão continua a abranger essas edições.
MENSAGENS_HISTORICAS_DAS_PROPOSTAS = {
    "b1d06de6aa28fee18b1c5374a8bd6c089717952e", "b49742b415ada3be260645216cf922add84005f9",
    "81b357e95e702ed67335f3797cc5ee61ed18ff4c", "155cfd523b53a5fb09768ba60169104ffee93da5",
    "d294b97c6c791865fb06d250ba9680bf412812ee", "df33288b0a0ab8879d2d7436b92d93e7bdcf84ad",
    "7913916d996d98198101063973d2f36f993cb3f5", "9bde6a21e46a3261b34e911fad3212d4f1325cea",
    "6f1c4a592c75bde5dbee3e5493c66bd7b0ccf87f", "66515de0a8f4095afdc5e9b82c5641e3fe11d782",
    "7d0a1a33555c866595fe29591447e98dfe95f357",
}
OBRIGATORIOS = {
    "README.md", "AGENTS.md", "PC-PRINCIPAL.md", "DELL.md", "GUARDRAILS.md",
    "REGISTRO.md", "sincronizar.py", "testar_guardrails.py", ".github/workflows/validar.yml",
    "testar_sincronizacao.py",
}
IMAGEM = "ensaios/amostras/tela-captura.png"
SHA_IMAGEM = "9d20214d7f7cf21e70f0e6b68cb49d71d3ddb7e6205ccce09d8932baaf505602"
ENSAIOS = {"ensaios/calibrar_contexto.py", "ensaios/ensaio_busca.py",
           "ensaios/economia_codex.py", "ensaios/amostra_codex.py"}
MATERIAIS_ENSAIO = ENSAIOS | {IMAGEM, "ensaios/registro-codex.csv"}
RECONCILIACAO = {"windows/reconciliar_inventario.py", "windows/testar_reconciliacao.py"}
RECIBOS = "ensaios/ensaio_recibos.py"
PERMITIDOS = OBRIGATORIOS | MATERIAIS_ENSAIO | {
    ".gitattributes", ".codex/config.toml", "windows/Inicio-PC.md",
    "windows/Inventario-Olivia.ps1", "windows/Piloto-PC.md",
    "windows/Piloto-PC.ps1", "windows/Testar-Piloto-PC.ps1", RECIBOS,
} | RECONCILIACAO

# Só a distribuição final. A validação de revisões anteriores não exige esta pasta.
MANIFESTO_OLIVIA = "olivia/manifesto.json"
SHA_MANIFESTO_OLIVIA = "90d0810733368d43b32c805684daed24eb2eae201256ff86c2c4e964c1652b49"
PASTAS_OLIVIA = {
    "olivia": (
        "CHANGELOG.md", "README.md", "manifesto.json", "verificar.py",
    ),
    "olivia/atlas": (
        "Catalogo-113.csv", "Cenarios-256.csv", "README.md", "Ranking-20.csv", "estudos.json",
        "resultados.md",
    ),
    "olivia/diagramas": (
        "README.md",
    ),
    "olivia/diagramas/experimentos/lote-01/x01": (
        "x01.html", "x01.md", "x01.pdf", "x01.svg",
    ),
    "olivia/diagramas/experimentos/lote-01/x02": (
        "x02.html", "x02.md", "x02.pdf", "x02.svg",
    ),
    "olivia/diagramas/experimentos/lote-01/x05": (
        "x05.html", "x05.md", "x05.pdf", "x05.svg",
    ),
    "olivia/diagramas/experimentos/lote-02/x03": (
        "x03.html", "x03.md", "x03.pdf", "x03.svg",
    ),
    "olivia/diagramas/experimentos/lote-02/x04": (
        "x04.html", "x04.md", "x04.pdf", "x04.svg",
    ),
    "olivia/diagramas/experimentos/lote-02/x06": (
        "x06.html", "x06.md", "x06.pdf", "x06.svg",
    ),
    "olivia/diagramas/experimentos/lote-02/x10": (
        "x10.html", "x10.md", "x10.pdf", "x10.svg",
    ),
    "olivia/diagramas/experimentos/lote-03/x07": (
        "x07.html", "x07.md", "x07.pdf", "x07.svg",
    ),
    "olivia/diagramas/experimentos/lote-03/x08": (
        "x08.html", "x08.md", "x08.pdf", "x08.svg",
    ),
    "olivia/diagramas/experimentos/lote-03/x09": (
        "x09.html", "x09.md", "x09.pdf", "x09.svg",
    ),
    "olivia/diagramas/oficiais/apresentacao": (
        "o01.html", "o01.md", "o01.pdf", "o01.svg",
    ),
    "olivia/diagramas/oficiais/tecnico": (
        "o02.html", "o02.md", "o02.pdf", "o02.svg",
    ),
    "olivia/docs": (
        "architecture.md", "coordination.md", "criterios.md", "decisions.md", "feature-map.md",
        "getting-started.md", "glossary.md", "limitations.md", "navigation.md", "privacy.md",
        "recovery.md", "references.md",
    ),
    "olivia/docs/cadernos": (
        "a1.md", "a2.md", "a3.md", "a4.md", "a5.md", "a6.md", "h2.md", "h3.md", "h4.md",
    ),
    "olivia/fontes": (
        "README.md", "apresentacao.py", "arquitetura.py", "contratos.json", "edicoes.py",
        "engenharia.js", "esquema.json", "experimentos.py", "gerar.py", "grafico.py", "grupo1.py",
        "grupo2.py", "grupo3.py", "lote1.inc", "lote1.js", "lote1.txt", "lote2.inc", "lote2.js",
        "lote2.txt", "lote3.inc", "lote3.js", "lote3.txt", "mascaras.js", "motor.js", "pagina.py",
        "painel.js", "reserva.cjs", "tecnico.inc", "tema.css",
    ),
    "olivia/laboratorio": (
        "README.md", "atlas.py", "congelado.json", "contraprovas.json", "contratos.cjs",
        "correcao.py", "estado.py", "intercambio.py", "julgar.cjs", "lote1.cjs", "lote2.cjs",
        "lote3.cjs", "politicas.py", "reconstruir.py", "reler.cjs", "reproducao.md",
        "retomada.json", "rodar.py", "roteiro.cjs",
    ),
    "olivia/templates": (
        "README.md",
    ),
    "olivia/verificacao": (
        "cobertura.md", "etapas.json", "navegador.json", "paridade.md", "resultados.json",
    ),
}
EDICAO_OLIVIA = {f"{pasta}/{nome}" for pasta, nomes in PASTAS_OLIVIA.items() for nome in nomes}
PERMITIDOS |= EDICAO_OLIVIA

PADROES_PRIVADOS = {
    "chave privada": r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----",
    "credencial reconhecível": r"\b(?:gh[pousr]_[a-zA-Z0-9]{30,}|github_pat_[a-zA-Z0-9_]{50,}|sk-(?:proj-)?[a-zA-Z0-9_-]{32,})\b",
    "credencial incorporada em URL": r"https?://[^\s/@:]+:[^\s/@]+@",
    "perfil pessoal do Windows": r"(?i)\b[A-Z]:[\\/]Users[\\/](?!Public\b|<|%|\$)[a-z0-9_.-]+",
    "link de conversa pessoal": r"(?:codex://threads/|chatgpt\.com/(?:c|s|share)/)[a-zA-Z0-9_-]{8,}",
}
LINK = re.compile(r'\[[^\]\n]*\]\((?:<([^>\n]+)>|([^\s)]+))(?:\s+"[^"]*")?\)')


class Falha(Exception):
    """Interrompe antes de sobrescrever ou publicar uma edição duvidosa."""


def git(raiz, *args, aceitar=(0,), entrada=None):
    ambiente = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    resultado = subprocess.run(["git", *args], cwd=raiz, env=ambiente, input=entrada, capture_output=True)
    if resultado.returncode not in aceitar:
        # As mensagens do transporte podem conter URLs autenticadas e valores privados.
        raise Falha(f"Git falhou em {args[0]} (código {resultado.returncode}). "
                    "Confira conectividade, acesso, identidade Git e alterações em conflito.")
    return resultado


def oid(raiz, ref):
    return git(raiz, "rev-parse", "--verify", ref).stdout.decode().strip()


def versoes_editoriais(raiz, ref):
    if ref is None:
        return {}
    versoes = {}
    for linha in git(raiz, "ls-tree", ref, "--", *ARQUIVOS_DA_EDICAO).stdout.decode().splitlines():
        cabecalho, nome = linha.split("\t", 1)
        versoes[nome] = cabecalho.split()[2]
    return versoes


def conferir_registro(anterior, atual):
    if anterior.get("REGISTRO.md") == atual.get("REGISTRO.md"):
        alterados = [nome for nome in PLANOS_COM_REGISTRO if anterior.get(nome) != atual.get(nome)]
        if alterados:
            raise Falha("Atualize REGISTRO.md na mesma edição que " + ", ".join(alterados) + ".")


def nomes_indexados(raiz):
    saida = git(raiz, "ls-files", "-z").stdout
    return {os.fsdecode(item) for item in saida.split(b"\0") if item}


def validar_nomes(nomes, exigir_todos=True):
    if nomes - PERMITIDOS:
        raise Falha("Há caminho indexado ou versionado fora da lista de publicação. Revise o índice local.")
    if exigir_todos and OBRIGATORIOS - nomes:
        raise Falha("Arquivo obrigatório ausente: " + ", ".join(sorted(OBRIGATORIOS - nomes)))


def ler_checkout(raiz):
    validar_nomes(nomes_indexados(raiz), exigir_todos=False)
    dados = {}
    for nome in sorted(PERMITIDOS):
        caminho = raiz / nome
        if any(item.is_symlink() for item in (caminho, *caminho.parents) if item != raiz and raiz in item.parents):
            raise Falha(f"Link simbólico em {nome}.")
        if caminho.is_file():
            dados[nome] = caminho.read_bytes()
        elif caminho.exists():
            raise Falha(f"Esperado arquivo regular em {nome}.")
    return dados


def ler_arvore(raiz, ref):
    dados = {}
    for item in git(raiz, "ls-tree", "-rz", ref).stdout.split(b"\0"):
        if not item:
            continue
        cabecalho, caminho = item.split(b"\t", 1)
        nome = os.fsdecode(caminho)
        modo, tipo, objeto = cabecalho.decode().split()
        validar_nomes({nome}, exigir_todos=False)
        if modo not in ("100644", "100755") or tipo != "blob":
            raise Falha(f"Tipo de arquivo inesperado em {nome}.")
        dados[nome] = git(raiz, "cat-file", "blob", objeto).stdout
    return dados


def linhas_editoriais(texto):
    cerca = ""
    for numero, linha in enumerate(texto.splitlines(), start=1):
        marca = re.match(r"^\s*(`{3,}|~{3,})", linha)
        if marca:
            if not cerca:
                cerca = marca[1]
            elif marca[1].startswith(cerca) and not linha[marca.end():].strip():
                cerca = ""
            continue
        if not cerca:
            yield numero, linha


def conferir_privacidade(texto, origem):
    for risco, padrao in PADROES_PRIVADOS.items():
        achado = re.search(padrao, texto)
        if achado:
            linha = texto.count("\n", 0, achado.start()) + 1
            raise Falha(f"{origem}, linha {linha}: revisar {risco}. Valor omitido.")


def conferir_mensagem(texto, origem):
    conferir_privacidade(texto, origem)
    linhas = texto.splitlines()
    if "\0" in texto or len(linhas) < 3 or not linhas[0].strip() or linhas[1].strip():
        raise Falha(f"{origem} requer título, linha em branco e corpo conforme o README.")
    preenchidas = set()
    secao = None
    for linha in linhas[2:]:
        conteudo = linha.strip()
        if conteudo in SECOES_MENSAGEM:
            secao = conteudo
        elif secao and re.search(r"\w", conteudo):
            preenchidas.add(secao)
    faltantes = [secao for secao in SECOES_MENSAGEM if secao not in preenchidas]
    if faltantes:
        raise Falha(f"{origem} precisa de explicação em " + ", ".join(faltantes) + ". Consulte o README.")


def revisoes_no_intervalo(raiz, base, topo):
    intervalo = f"{base}..{topo}" if base else topo
    saida = git(raiz, "rev-list", "--parents", intervalo, "--").stdout.decode()
    return [linha.split() for linha in saida.splitlines()]


def conferir_mensagem_do_commit(raiz, revisao):
    mensagem = git(raiz, "show", "-s", "--no-notes", "--no-show-signature",
                   "--encoding=UTF-8", "--format=%B", revisao).stdout.decode("utf-8")
    origem = f"Commit {revisao[:12]}"
    if revisao in MENSAGENS_HISTORICAS_DAS_PROPOSTAS:
        conferir_privacidade(mensagem, origem)
        return False
    conferir_mensagem(mensagem, origem)
    return True


def conferir_distribuicao(dados):
    presentes = EDICAO_OLIVIA.intersection(dados)
    if not presentes:
        return
    if presentes != EDICAO_OLIVIA:
        raise Falha("Distribuição da Oliv’IA incompleta. Preserve a edição anterior.")
    manifesto = dados[MANIFESTO_OLIVIA]
    if hashlib.sha256(manifesto).hexdigest() != SHA_MANIFESTO_OLIVIA:
        raise Falha("O manifesto da Oliv’IA diverge da edição revisada.")
    itens = json.loads(manifesto)["arquivos"]
    if {"olivia/" + nome for nome in itens} != EDICAO_OLIVIA - {MANIFESTO_OLIVIA}:
        raise Falha("Inventário divergente na distribuição da Oliv’IA.")
    for nome, item in itens.items():
        conteudo = dados["olivia/" + nome]
        if len(conteudo) != item["bytes"] or hashlib.sha256(conteudo).hexdigest() != item["sha256"]:
            raise Falha(f"Arquivo divergente na distribuição da Oliv’IA em {nome}.")


def conferir_textos(dados):
    validar_nomes(set(dados))
    conferir_distribuicao(dados)
    textos = {}
    for nome, conteudo in dados.items():
        if nome in EDICAO_OLIVIA and nome.endswith(".pdf"):
            # Somente os doze PDFs verificados byte a byte pelo manifesto fixado.
            continue
        if nome == IMAGEM:
            if hashlib.sha256(conteudo).hexdigest() != SHA_IMAGEM:
                raise Falha("A imagem diverge do painel fictício aprovado para publicação.")
            continue
        try:
            texto = conteudo.decode("utf-8-sig")
        except UnicodeDecodeError as erro:
            raise Falha(f"{nome} deve conter texto UTF-8.") from erro
        if not texto.strip() or "\0" in texto:
            raise Falha(f"Arquivo vazio ou binário: {nome}.")
        conferir_privacidade(texto, nome)
        if nome.endswith(".md"):
            textos[nome] = texto

    ancoras = {}
    for nome, texto in textos.items():
        ids = set()
        for _, linha in linhas_editoriais(texto):
            ids.update(re.findall(r'<a\s+(?:id|name)=["\']([^"\']+)["\']', linha))
            titulo = re.match(r"^#{1,6}\s+(.+?)(?:\s+#+)?$", linha)
            if titulo:
                base = re.sub(r"[^\w -]", "", titulo[1].lower()).replace(" ", "-")
                ancora, sufixo = base, 0
                while ancora in ids:
                    sufixo += 1
                    ancora = f"{base}-{sufixo}"
                ids.add(ancora)
        ancoras[nome] = ids
    for nome, texto in textos.items():
        for numero, linha in linhas_editoriais(texto):
            for link in LINK.finditer(re.sub(r"`[^`]*`", "", linha)):
                url = urlsplit(link[1] or link[2])
                if url.scheme in ("http", "https", "mailto"):
                    continue
                caminho = unquote(url.path)
                destino = posixpath.normpath(str(PurePosixPath(nome).parent / caminho)) if caminho else nome
                if (url.scheme or url.netloc or destino not in dados
                        or (url.fragment and unquote(url.fragment) not in ancoras.get(destino, set()))):
                    raise Falha(f"{nome}, linha {numero}: destino local ou âncora inválida.")


def validar(dados):
    conferir_textos(dados)
    programas = ["testar_guardrails.py"]
    materiais = set(programas)
    if MATERIAIS_ENSAIO <= dados.keys():
        programas.extend(sorted(ENSAIOS))
        materiais.update(MATERIAIS_ENSAIO)
    if RECONCILIACAO <= dados.keys():
        programas.append("windows/testar_reconciliacao.py")
        materiais.update(RECONCILIACAO)
    if RECIBOS in dados:
        programas.append(RECIBOS)
        materiais.add(RECIBOS)
    # Os ensaios recebem exatamente os bytes conferidos, inclusive antes do commit.
    with tempfile.TemporaryDirectory() as temporario:
        for nome in materiais:
            copia = Path(temporario) / nome
            copia.parent.mkdir(parents=True, exist_ok=True)
            copia.write_bytes(dados[nome])
        for nome in programas:
            caminho = Path(temporario) / nome
            resultado = subprocess.run([sys.executable, "-B", str(caminho), "--check"],
                                       cwd=caminho.parent, capture_output=True, timeout=90)
            if resultado.returncode:
                raise Falha(f"Ensaio reprovado. Rode {nome} --check para depurar.")


def confirmar_origem(raiz):
    permitidas = {f"https://github.com/{PROJETO}", f"git@github.com:{PROJETO}",
                  f"ssh://git@github.com/{PROJETO}"}
    for modo in ([], ["--push"]):
        urls = git(raiz, "remote", "get-url", *modo, "--all", "origin").stdout.decode().splitlines()
        if len(urls) != 1 or urls[0].removesuffix(".git") not in permitidas:
            raise Falha("A origem configurada para leitura ou envio diverge do repositório da Oliv’IA.")


def remoto(raiz):
    consulta = git(raiz, "ls-remote", "--exit-code", "--heads", "origin", "refs/heads/main", aceitar=(0, 2))
    return consulta.stdout.split()[0].decode() if consulta.returncode == 0 else None


def atualizar(raiz):
    if git(raiz, "symbolic-ref", "--quiet", "HEAD", aceitar=(0, 1)).returncode:
        raise Falha("Escolha uma branch de trabalho antes da sincronização.")
    confirmar_origem(raiz)
    validar_nomes(nomes_indexados(raiz), exigir_todos=False)
    alterados_no_indice = git(raiz, "diff", "--cached", "--name-only", "--no-renames", "-z").stdout
    validar_nomes({os.fsdecode(i) for i in alterados_no_indice.split(b"\0") if i}, exigir_todos=False)
    if git(raiz, "ls-files", "-u", "-z").stdout:
        raise Falha("Há um conflito pendente no índice. Preserve as versões para reconciliação.")
    topo = remoto(raiz)
    if topo is None:
        return None
    git(raiz, "fetch", "--no-tags", "origin", "refs/heads/main")
    topo = oid(raiz, "FETCH_HEAD")
    tem_head = git(raiz, "rev-parse", "--verify", "--quiet", "HEAD", aceitar=(0, 1)).returncode == 0
    if tem_head:
        if git(raiz, "merge-base", "--is-ancestor", topo, "HEAD", aceitar=(0, 1)).returncode == 0:
            return topo
        if git(raiz, "merge-base", "--is-ancestor", "HEAD", topo, aceitar=(0, 1)).returncode != 0:
            raise Falha("O histórico local divergiu de main. Registre as duas revisões e reconcilie as mudanças.")
    conferir_textos(ler_arvore(raiz, topo))
    git(raiz, "merge", "--ff-only", "--no-overwrite-ignore", topo)
    return topo


def publicar(raiz, arquivo_mensagem=None):
    topo = atualizar(raiz)
    dados = ler_checkout(raiz)
    validar(dados)
    arvore = oid(raiz, "HEAD^{tree}") if git(raiz, "rev-parse", "--verify", "--quiet", "HEAD", aceitar=(0, 1)).returncode == 0 else None
    anterior = versoes_editoriais(raiz, arvore)
    # Conferir antes do git add preserva até seleções parciais do índice em caso de falha.
    hashes = git(raiz, "hash-object", "--", *ARQUIVOS_DA_EDICAO).stdout.decode().splitlines()
    conferir_registro(anterior, dict(zip(ARQUIVOS_DA_EDICAO, hashes)))
    alteracoes = git(raiz, "status", "--porcelain=v1", "-z", "--untracked-files=all",
                     "--no-renames", "--", *sorted(PERMITIDOS)).stdout
    if alteracoes:
        if arquivo_mensagem is None:
            raise Falha("Para criar um commit, informe --mensagem ARQUIVO com a explicação da edição.")
        mensagem = arquivo_mensagem.read_text(encoding="utf-8-sig").rstrip("\n") + "\n"
        conferir_mensagem(mensagem, "Mensagem da edição")
        caminhos = sorted(set(dados) | nomes_indexados(raiz))
        git(raiz, "add", "-A", "--", *caminhos)
        candidata = git(raiz, "write-tree").stdout.decode().strip()
        if candidata != arvore:
            conferir_registro(anterior, versoes_editoriais(raiz, candidata))
            validar(ler_arvore(raiz, candidata))
            git(raiz, "commit", "--cleanup=verbatim", "-F", "-", entrada=mensagem.encode("utf-8"))
    local = oid(raiz, "HEAD")
    # Uma tentativa anterior pode ter criado um commit e perdido o recibo.
    # Conferir todas as árvores que seriam enviadas evita vazar um arquivo já retirado.
    for revisao, *pais in revisoes_no_intervalo(raiz, topo, local):
        conferir_mensagem_do_commit(raiz, revisao)
        conferir_registro(versoes_editoriais(raiz, pais[0] if pais else None), versoes_editoriais(raiz, revisao))
        conferir_textos(ler_arvore(raiz, revisao))
    if topo != local:
        git(raiz, "push", "--no-follow-tags", "origin", f"{local}:refs/heads/main")
    if remoto(raiz) != local:
        raise Falha("O SHA remoto diverge do local. Retome a consulta antes de repetir o envio.")
    return local


def main():
    opcoes = argparse.ArgumentParser(description=__doc__)
    grupo = opcoes.add_mutually_exclusive_group(required=True)
    grupo.add_argument("--check", action="store_true", help="conferir a edição local sem rede")
    grupo.add_argument("--atualizar", action="store_true", help="receber main por avanço rápido")
    grupo.add_argument("--publicar", action="store_true", help="receber, conferir, versionar e enviar a edição final")
    grupo.add_argument("--conferir-mensagens", nargs=2, metavar=("BASE", "TOPO"),
                       help="conferir cada commit posterior à base e alcançável pelo topo")
    opcoes.add_argument("--mensagem", type=Path, metavar="ARQUIVO",
                        help="texto UTF-8 a gravar no novo commit, conforme o modelo do README")
    args = opcoes.parse_args()
    if args.mensagem is not None and not args.publicar:
        opcoes.error("--mensagem acompanha --publicar")
    raiz = Path(__file__).resolve().parent
    try:
        if args.check:
            validar(ler_checkout(raiz))
            print("Edição final, referências locais e ensaio de guardrails conferidos.")
        elif args.atualizar:
            topo = atualizar(raiz)
            print(f"Revisão consultada em main: {topo or 'ainda sem referência'}.")
        elif args.conferir_mensagens:
            base, topo = args.conferir_mensagens
            revisoes = revisoes_no_intervalo(raiz, None if base == "0" * 40 else base, topo)
            quantidade = sum(conferir_mensagem_do_commit(raiz, revisao) for revisao, *_ in revisoes)
            print(f"Mensagens conferidas: {quantidade}. Revisões históricas no intervalo: {len(revisoes) - quantidade}.")
        else:
            print(f"Publicação verificada em origin/main: {publicar(raiz, args.mensagem)}")
    except (Falha, OSError, subprocess.TimeoutExpired, ValueError) as erro:
        opcoes.exit(1, f"Sincronização interrompida. {erro}\n")


if __name__ == "__main__":
    main()
