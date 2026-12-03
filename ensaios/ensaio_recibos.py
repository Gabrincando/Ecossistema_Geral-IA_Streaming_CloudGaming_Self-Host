"""Exercita W04 com um SQLite e rascunhos sintéticos em pastas temporárias."""

import hashlib
import os
import sqlite3
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
from threading import Barrier
from uuid import uuid4


class ReciboPerdido(RuntimeError):
    pass


def sha256(conteudo):
    return hashlib.sha256(conteudo).hexdigest()


def criar_sem_substituir(alvo, conteudo):
    with tempfile.NamedTemporaryFile(dir=alvo.parent, delete=False) as temporario:
        etapa = Path(temporario.name)
    try:
        with etapa.open("wb") as arquivo:
            arquivo.write(conteudo)
            arquivo.flush()
            os.fsync(arquivo.fileno())
        try:
            os.link(etapa, alvo)
        except FileExistsError:
            # Outra tentativa pode ter criado o destino. Conferir o efeito antes do recibo.
            return False
        return True
    finally:
        etapa.unlink(missing_ok=True)


def digest_no_destino(alvo):
    if alvo.is_symlink():
        return "divergente"
    try:
        if not alvo.is_file() and alvo.exists():
            return "divergente"
        return sha256(alvo.read_bytes())
    except FileNotFoundError:
        return None


def executar(pasta_de_ensaio, pedido, conteudo, perder_recibo=False):
    """Executa somente o efeito sintético que os testes reservaram para este diretório."""
    digest = sha256(conteudo)
    alvo = pasta_de_ensaio / f"{pedido.hex}.md"
    with closing(sqlite3.connect(pasta_de_ensaio / "efeitos.sqlite3", timeout=10)) as db:
        db.execute("""CREATE TABLE IF NOT EXISTS efeitos
                     (pedido TEXT PRIMARY KEY, esperado TEXT NOT NULL, recibo TEXT)""")
        # Persistir a intenção antes do primeiro efeito no arquivo.
        with db:
            db.execute("INSERT OR IGNORE INTO efeitos (pedido, esperado) VALUES (?, ?)",
                       (pedido.hex, digest))

        with db:
            db.execute("BEGIN IMMEDIATE")
            anterior, recibo = db.execute(
                "SELECT esperado, recibo FROM efeitos WHERE pedido = ?", (pedido.hex,)
            ).fetchone()
            if anterior != digest:
                return "intencao_divergente"
            encontrado = digest_no_destino(alvo)
            if recibo:
                return recibo if encontrado == digest else "destino_divergente"
            criado = False
            if encontrado is None:
                criado = criar_sem_substituir(alvo, conteudo)
                encontrado = digest_no_destino(alvo)
                if criado and perder_recibo:
                    raise ReciboPerdido("A execução terminou depois de gravar e antes de salvar o recibo.")
            if encontrado != digest:
                return "destino_divergente"
            recibo = "gravado" if criado else "recuperado"
            db.execute("UPDATE efeitos SET recibo = ? WHERE pedido = ?", (recibo, pedido.hex))
            return recibo


class RecuperacaoW04(unittest.TestCase):
    def setUp(self):
        area = tempfile.TemporaryDirectory()
        self.addCleanup(area.cleanup)
        self.pasta = Path(area.name)
        self.pedido = uuid4()
        self.alvo = self.pasta / f"{self.pedido.hex}.md"
        self.conteudo = b"# Rascunho sintetico\n"

    def test_recupera_apos_perda_do_recibo_sem_gravar_novamente(self):
        with self.assertRaises(ReciboPerdido):
            executar(self.pasta, self.pedido, self.conteudo, perder_recibo=True)
        self.assertEqual(self.alvo.read_bytes(), self.conteudo)
        antes = self.alvo.stat()
        self.assertEqual(executar(self.pasta, self.pedido, self.conteudo), "recuperado")
        self.assertEqual(executar(self.pasta, self.pedido, self.conteudo), "recuperado")
        self.assertEqual(self.alvo.stat().st_mtime_ns, antes.st_mtime_ns)
        self.assertEqual(list(self.pasta.glob("*.md")), [self.alvo])
        with closing(sqlite3.connect(self.pasta / "efeitos.sqlite3")) as db:
            self.assertEqual(db.execute("SELECT esperado, recibo FROM efeitos").fetchall(),
                             [(sha256(self.conteudo), "recuperado")])

    def test_bytes_divergentes_ficam_preservados(self):
        self.alvo.write_bytes(b"outro rascunho")
        self.assertEqual(executar(self.pasta, self.pedido, self.conteudo), "destino_divergente")
        self.assertEqual(self.alvo.read_bytes(), b"outro rascunho")
        with closing(sqlite3.connect(self.pasta / "efeitos.sqlite3")) as db:
            self.assertIsNone(db.execute("SELECT recibo FROM efeitos").fetchone()[0])

    def test_intencao_reatribuida_e_recusada(self):
        self.assertEqual(executar(self.pasta, self.pedido, self.conteudo), "gravado")
        self.assertEqual(executar(self.pasta, self.pedido, b"outro"), "intencao_divergente")
        self.assertEqual(self.alvo.read_bytes(), self.conteudo)

    def test_recibo_anterior_nao_recria_arquivo_ausente(self):
        self.assertEqual(executar(self.pasta, self.pedido, self.conteudo), "gravado")
        self.alvo.unlink()
        self.assertEqual(executar(self.pasta, self.pedido, self.conteudo), "destino_divergente")
        self.assertFalse(self.alvo.exists())

    def test_tentativas_concorrentes_convergem_no_mesmo_recibo(self):
        chegada = Barrier(2, timeout=5)

        def solicitar():
            chegada.wait()
            return executar(self.pasta, self.pedido, self.conteudo)

        with ThreadPoolExecutor(max_workers=2) as pool:
            primeira = pool.submit(solicitar)
            segunda = pool.submit(solicitar)
            self.assertEqual(primeira.result(timeout=20), "gravado")
            self.assertEqual(segunda.result(timeout=20), "gravado")
        self.assertEqual(list(self.pasta.glob("*.md")), [self.alvo])
        with closing(sqlite3.connect(self.pasta / "efeitos.sqlite3")) as db:
            self.assertEqual(db.execute("SELECT esperado, recibo FROM efeitos").fetchall(),
                             [(sha256(self.conteudo), "gravado")])


if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["--check"]):
        sys.exit("Uso: python3 ensaio_recibos.py [--check]")
    unittest.main(argv=sys.argv[:1], verbosity=2)
