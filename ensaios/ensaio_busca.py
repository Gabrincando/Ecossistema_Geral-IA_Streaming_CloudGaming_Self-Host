"""Busca lexical em dados fictícios, com SQLite FTS5 em memória. Uso: python3 ensaio_busca.py --check."""

import argparse
from contextlib import closing
import sqlite3
import sys
from typing import NamedTuple


class Trecho(NamedTuple):
    id: str
    projeto: str
    objeto: str
    vigente: bool
    origem: str  # Origem primária. Cópias ou espelhos mantêm o mesmo identificador.
    papel: str
    local: str
    texto: str

    def citar(self):
        return f"[{self.id} | {self.origem} | {self.local}] {self.texto}"


# A revisão retirada, o espelho, o acessório e o projeto vizinho figuram no acervo de ensaio.
ACERVO = (
    Trecho("ESP-1", "horta", "aspersor", False, "manual", "regra", "p.1 §2",
           "No modo névoa, a vazão pode ultrapassar 30 mL/min."),
    Trecho("ESP-2", "horta", "aspersor", True, "manual", "regra", "p.2 §3",
           "No modo névoa, a vazão não deve ultrapassar 30 mL/min."),
    Trecho("COP-2", "horta", "aspersor", True, "manual", "medição", "anexo §2",
           "Modo névoa: vazão registrada na cópia do manual, sem nova medição."),
    Trecho("LAB-7", "horta", "aspersor", True, "bancada", "medição", "folha 7 L4",
           "Em modo névoa, a vazão medida foi de 28 mL/min."),
    Trecho("CAB-3", "horta", "cabeçote", True, "bancada", "medição", "folha 3 L2",
           "No modo névoa, a vazão do cabeçote foi de 70 mL/h."),
    Trecho("VIZ-4", "vizinho", "aspersor", True, "oficina", "medição", "p.4 §1",
           "No modo névoa, a vazão foi de 90 mL/h."),
    Trecho("ROT-9", "horta", "aspersor", True, "embalagem", "aviso", "rótulo §1",
           "Limpar o aspersor depois de cada uso."),
)
CONSULTA = '"modo" AND "névoa" AND "vazão"'
PAPEIS = ("regra", "medição")


def indexar(banco, projeto, objeto):
    banco.execute(
        "CREATE TABLE acervo (id TEXT PRIMARY KEY, projeto TEXT, objeto TEXT, vigente INTEGER, "
        "origem TEXT, papel TEXT, local TEXT, texto TEXT)"
    )
    banco.executemany("INSERT INTO acervo VALUES (?,?,?,?,?,?,?,?)", ACERVO)
    banco.execute("CREATE VIRTUAL TABLE indice USING fts5(texto, tokenize='unicode61')")
    # Construir o índice do escopo autorizado antes de calcular relevância e fazer consultas.
    banco.execute(
        "INSERT INTO indice(rowid, texto) SELECT rowid, texto FROM acervo "
        "WHERE projeto = ? AND objeto = ? AND vigente = 1", (projeto, objeto)
    )


def buscar(banco):
    sql = """
        SELECT a.* FROM indice JOIN acervo AS a ON a.rowid = indice.rowid
        WHERE indice MATCH ?
        ORDER BY bm25(indice), a.id
    """
    return [Trecho(*linha) for linha in banco.execute(sql, (CONSULTA,))]


def montar(candidatos, limite):
    """Uma regra e uma medição de origens distintas. Só entra uma citação inteira."""
    contexto = ""
    usados = []
    for papel in PAPEIS:
        for trecho in candidatos:
            if trecho.papel != papel or any(outro.origem == trecho.origem for outro in usados):
                continue
            proposta = "\n".join(filter(None, (contexto, trecho.citar())))
            if len(proposta.encode("utf-8")) <= limite:
                contexto = proposta
                usados.append(trecho)
                break
    faltam = [papel for papel in PAPEIS if all(t.papel != papel for t in usados)]
    return contexto, usados, faltam


def executar(verificar):
    with closing(sqlite3.connect(":memory:")) as banco:
        indexar(banco, "horta", "aspersor")
        indexados = {linha[0] for linha in banco.execute(
            "SELECT a.id FROM indice JOIN acervo AS a ON a.rowid = indice.rowid"
        )}
        candidatos = buscar(banco)
        # Retirar a bancada do índice simula uma fonte indisponível à busca.
        banco.execute("DELETE FROM indice WHERE rowid IN (SELECT rowid FROM acervo WHERE origem='bancada')")
        sem_bancada = buscar(banco)

    # Verdade-terreno do conjunto fictício, usada exclusivamente na avaliação.
    gabarito = {"ESP-2", "LAB-7"}
    encontrados = {t.id for t in candidatos}
    print(f"SQLite {sqlite3.sqlite_version} / FTS5 em memória | índice fictício de escopo autorizado")
    print(f"Consulta: {CONSULTA} | {len(candidatos)} candidatos vigentes do objeto/projeto; "
          f"recuperação das evidências de referência {len(encontrados & gabarito)}/{len(gabarito)}.")
    cenarios = (
        ("cabe", candidatos, 192, gabarito, []),
        ("orçamento curto", candidatos, 110, {"ESP-2"}, ["medição"]),
        ("origem independente ausente", sem_bancada, 192, {"ESP-2"}, ["medição"]),
    )
    erros = []
    for nome, itens, limite, esperados, pendencias in cenarios:
        texto, selecionados, faltam = montar(itens, limite)
        tamanho = len(texto.encode("utf-8"))
        situacao = "incompleto; falta " + ", ".join(faltam) if faltam else "completo"
        print(f"{nome}: {situacao} | {tamanho}/{limite} bytes UTF-8 | "
              f"{len(selecionados)}/2 papéis | evidências: {', '.join(t.id for t in selecionados)}.")
        if nome == "cabe":
            print(texto)
        if verificar:
            ids = {t.id for t in selecionados}
            literais = ["não deve ultrapassar 30 mL/min."]
            if "LAB-7" in esperados:
                literais.append("vazão medida foi de 28 mL/min.")
            if (ids != esperados or faltam != pendencias or tamanho > limite
                    or len({t.origem for t in selecionados}) != len(selecionados)
                    or any(literal not in texto for literal in literais)):
                erros.append(nome)
            # Uma unidade a menos do que o contexto completo deve ser insuficiente.
            if nome == "cabe" and (montar(itens, tamanho)[2] or not montar(itens, tamanho - 1)[2]):
                erros.append("fronteira exata do orçamento")
    if verificar and (indexados != {"ESP-2", "COP-2", "LAB-7", "ROT-9"}
                      or encontrados != {"ESP-2", "COP-2", "LAB-7"}):
        erros.append("isolamento das fontes por objeto, projeto e versão")
    print("Limites: bytes incluem citações e separador; não são tokens. "
          "Amostra lexical fechada com metadados de origem e papel conhecidos; sem LLM ou medição de VRAM.")
    if erros:
        raise SystemExit("Falhou: " + ", ".join(erros))
    if verificar:
        print("Verificações aprovadas: 3 cenários, fronteira exata, literais e isolamento.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="conferir resultados e sinalizar regressões")
    try:
        executar(parser.parse_args().check)
    except sqlite3.OperationalError as erro:
        if "no such module: fts5" in str(erro).lower():
            sys.exit("Este ensaio requer SQLite com a extensão FTS5 habilitada.")
        raise
