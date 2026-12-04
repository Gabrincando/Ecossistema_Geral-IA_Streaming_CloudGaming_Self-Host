"""Exercita a publicação em repositórios descartáveis locais, sem credenciais."""

import contextlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import sincronizar as fluxo


def mensagem_ensaio(titulo):
    return f"""{titulo}

Etapa e objetivo
Exercitar a publicação de uma edição em dois repositórios temporários.

Alterações e motivos
A ficha e o registro usam dados fictícios para permitir repetir o ensaio.

Impacto no ambiente
O leitor do repositório de destino pode consultar a versão da ficha e o motivo.

Verificação e evidências
O teste compara a referência main do destino com o commit da cópia de trabalho.

Pendências e próximo passo
Consultar a mensagem pelo identificador recebido e conferir a próxima edição.
"""


class Sincronizacao(unittest.TestCase):
    def setUp(self):
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.pasta = Path(self.tmp.name)
        self.remoto = self.pasta / "arquivo.git"
        self.repo = self.pasta / "edicao"
        self.repo.mkdir()
        self.mensagem = self.pasta / "explicação da edição.txt"
        self.mensagem.write_text(mensagem_ensaio("Publicar a ficha de ensaio"), encoding="utf-8")
        fluxo.git(self.pasta, "init", "--bare", "--initial-branch=main", str(self.remoto))
        fluxo.git(self.repo, "init", "--initial-branch=work")
        self.identidade(self.repo)
        fluxo.git(self.repo, "remote", "add", "origin", str(self.remoto))
        for nome in fluxo.OBRIGATORIOS:
            arq = self.repo / nome
            arq.parent.mkdir(parents=True, exist_ok=True)
            arq.write_text("print('ok')\n" if nome.endswith(".py") else "# Exemplo\n", encoding="utf-8")
        (self.repo / "README.md").write_text("[Consultar](PC-PRINCIPAL.md#exemplo)\n", encoding="utf-8")

    def identidade(self, raiz):
        fluxo.git(raiz, "config", "user.name", "Ensaio")
        fluxo.git(raiz, "config", "user.email", "teste@example.invalid")

    def registrar(self, raiz, texto):
        with (raiz / "REGISTRO.md").open("a", encoding="utf-8") as registro:
            registro.write(f"\n{texto}\n")

    @contextlib.contextmanager
    def origem_de_ensaio(self):
        # Só a comparação da URL oficial é substituída por uma comparação equivalente local.
        def conferir(raiz):
            self.assertEqual(fluxo.git(raiz, "remote", "get-url", "origin").stdout.decode().strip(), str(self.remoto))
        with patch.object(fluxo, "confirmar_origem", conferir):
            yield

    def test_destino_independente_para_busca_e_envio(self):
        with self.assertRaises(fluxo.Falha):
            fluxo.confirmar_origem(self.repo)
        fluxo.git(self.repo, "remote", "set-url", "origin", "https://github.com/" + fluxo.PROJETO + ".git")
        fluxo.confirmar_origem(self.repo)
        fluxo.git(self.repo, "remote", "set-url", "--push", "origin", str(self.remoto))
        with self.assertRaises(fluxo.Falha):
            fluxo.confirmar_origem(self.repo)

    def test_primeira_edicao_retirada_e_retomada(self):
        (self.repo / "rascunho-local").write_text("fora da publicação", encoding="utf-8")
        estilo = self.repo / ".gitattributes"
        estilo.write_text("*.md text eol=lf\n", encoding="utf-8")
        with self.origem_de_ensaio():
            a = fluxo.publicar(self.repo, self.mensagem)
            self.assertEqual(a, fluxo.publicar(self.repo))
            self.assertNotIn("rascunho-local", fluxo.ler_arvore(self.repo, a))
            estilo.unlink()
            fluxo.git(self.repo, "add", "-u", "--", ".gitattributes")
            (self.repo / "DELL.md").write_text("# Nova revisão\n", encoding="utf-8")
            self.registrar(self.repo, "Nova revisão do Dell.")
            self.mensagem.write_text(mensagem_ensaio("Revisar a ficha do Dell no ensaio"), encoding="utf-8")
            # Simula perda de transporte depois do commit e antes do push.
            git_real = fluxo.git
            def falhar_no_push(raiz, *args, **kwargs):
                if args[0] == "push":
                    raise fluxo.Falha("falha de transporte simulada")
                return git_real(raiz, *args, **kwargs)
            with patch.object(fluxo, "git", falhar_no_push), self.assertRaises(fluxo.Falha):
                fluxo.publicar(self.repo, self.mensagem)
            pendente = fluxo.oid(self.repo, "HEAD")
            self.assertNotEqual(a, pendente)
            self.assertEqual(a, fluxo.remoto(self.repo))
            self.assertEqual(pendente, fluxo.publicar(self.repo))
            self.assertNotIn(".gitattributes", fluxo.ler_arvore(self.repo, pendente))

    def test_mensagem_com_acentos_e_quebras_do_windows_chega_ao_destino(self):
        texto = mensagem_ensaio("Documentar a recuperação da edição de ensaio")
        self.mensagem.write_bytes(texto.replace("\n", "\r\n").encode("utf-8-sig"))
        with self.origem_de_ensaio():
            revisao = fluxo.publicar(self.repo, self.mensagem)
            gravada = fluxo.git(self.remoto, "log", "-1", "--format=format:%B", revisao).stdout
            self.assertEqual(gravada.decode("utf-8"), texto)
            self.assertEqual(fluxo.publicar(self.repo), revisao)

    def test_mensagem_ausente_incompleta_ou_privada_preserva_indice_e_destino(self):
        with self.origem_de_ensaio():
            base = fluxo.publicar(self.repo, self.mensagem)
            self.registrar(self.repo, "Parcela selecionada.")
            fluxo.git(self.repo, "add", "REGISTRO.md")
            self.registrar(self.repo, "Parcela em revisão.")
            indice = fluxo.git(self.repo, "write-tree").stdout
            with self.assertRaisesRegex(fluxo.Falha, "--mensagem"):
                fluxo.publicar(self.repo)
            segredo = "gh" + "p_" + "x" * 38
            texto = mensagem_ensaio("Documentar o ensaio do índice")
            for conteudo, erro in (
                ("Atualiza a edição final", "corpo"),
                (texto.split("Pendências e próximo passo")[0] + "Pendências e próximo passo\n", "Pendências"),
                (texto + segredo, "credencial"),
            ):
                with self.subTest(erro=erro):
                    self.mensagem.write_text(conteudo, encoding="utf-8")
                    with self.assertRaisesRegex(fluxo.Falha, erro) as falha:
                        fluxo.publicar(self.repo, self.mensagem)
                    self.assertNotIn(segredo, str(falha.exception))
                    self.assertEqual(fluxo.git(self.repo, "write-tree").stdout, indice)
                    self.assertEqual(fluxo.oid(self.repo, "HEAD"), base)
                    self.assertEqual(fluxo.remoto(self.repo), base)

    def test_lote_com_commit_intermediario_sem_explicacao(self):
        with self.origem_de_ensaio():
            fluxo.git(self.repo, "add", "-A")
            fluxo.git(self.repo, "commit", "-m", "Edição histórica já publicada")
            base = fluxo.oid(self.repo, "HEAD")
            fluxo.git(self.repo, "push", "origin", "HEAD:refs/heads/main")
            self.assertEqual(fluxo.publicar(self.repo), base)
            fluxo.git(self.repo, "commit", "--allow-empty", "-m", "Edição nova sem corpo")
            incompleta = fluxo.oid(self.repo, "HEAD")
            fluxo.git(self.repo, "commit", "--allow-empty", "-m", mensagem_ensaio("Conferir a última edição"))
            topo = fluxo.oid(self.repo, "HEAD")
            self.assertEqual(len(fluxo.revisoes_no_intervalo(self.repo, incompleta, topo)), 1)
            with self.assertRaisesRegex(fluxo.Falha, incompleta[:12]):
                fluxo.publicar(self.repo)
            self.assertEqual(fluxo.remoto(self.repo), base)

    def test_mensagem_de_proposta_preexistente_e_novo_commit_na_mesma_branch(self):
        with self.origem_de_ensaio():
            base = fluxo.publicar(self.repo, self.mensagem)
            fluxo.git(self.repo, "commit", "--allow-empty", "-m", "Proposta anterior ao padrão")
            legado = fluxo.oid(self.repo, "HEAD")
            with patch.object(fluxo, "MENSAGENS_HISTORICAS_DAS_PROPOSTAS", {legado}):
                fluxo.git(self.repo, "commit", "--allow-empty", "-m", "Nova revisão sem corpo")
                nova = fluxo.oid(self.repo, "HEAD")
                with self.assertRaisesRegex(fluxo.Falha, nova[:12]):
                    fluxo.publicar(self.repo)
                self.assertEqual(fluxo.remoto(self.repo), base)
                fluxo.git(self.repo, "commit", "--amend", "--allow-empty", "-m", mensagem_ensaio("Completar a proposta"))
                self.assertEqual(fluxo.publicar(self.repo), fluxo.oid(self.repo, "HEAD"))

    def test_fast_forward_conflito_e_divergencia(self):
        with self.origem_de_ensaio():
            primeiro = fluxo.publicar(self.repo, self.mensagem)
            outro = self.pasta / "outro"
            fluxo.git(self.pasta, "clone", str(self.remoto), str(outro))
            self.identidade(outro)
            (outro / "DELL.md").write_text("# Outra edição\n", encoding="utf-8")
            self.registrar(outro, "Outra edição do Dell.")
            segundo = fluxo.publicar(outro, self.mensagem)
            self.assertNotEqual(primeiro, segundo)
            arquivo = self.repo / "DELL.md"
            arquivo.write_text("# Em trabalho\n", encoding="utf-8")
            with self.assertRaises(fluxo.Falha):
                fluxo.atualizar(self.repo)
            self.assertEqual(arquivo.read_text(encoding="utf-8"), "# Em trabalho\n")
            self.assertEqual(fluxo.oid(self.repo, "HEAD"), primeiro)
            fluxo.git(self.repo, "restore", "DELL.md")
            self.assertEqual(fluxo.atualizar(self.repo), segundo)
            self.assertEqual(arquivo.read_text(encoding="utf-8"), "# Outra edição\n")
            for pasta, titulo in [(self.repo, "Local"), (outro, "Remota")]:
                (pasta / "DELL.md").write_text("# " + titulo + "\n", encoding="utf-8")
                self.registrar(pasta, titulo)
                fluxo.git(pasta, "commit", "-am", mensagem_ensaio(titulo))
            local = fluxo.oid(self.repo, "HEAD")
            remoto = fluxo.publicar(outro)
            with self.assertRaises(fluxo.Falha):
                fluxo.publicar(self.repo)
            self.assertEqual(fluxo.oid(self.repo, "HEAD"), local)
            self.assertEqual(fluxo.remoto(self.repo), remoto)

    def test_conteudo_privado_indice_e_historico(self):
        with self.origem_de_ensaio():
            inicial = fluxo.publicar(self.repo, self.mensagem)
            doc = self.repo / "DELL.md"
            secreto = "gh" + "p_" + "z" * 38
            doc.write_text(secreto, encoding="utf-8")
            with self.assertRaises(fluxo.Falha) as falha:
                fluxo.publicar(self.repo)
            self.assertNotIn(secreto, str(falha.exception))
            fluxo.git(self.repo, "restore", "DELL.md")
            (self.repo / "privado.txt").write_text("rascunho", encoding="utf-8")
            fluxo.git(self.repo, "add", "privado.txt")
            with self.assertRaises(fluxo.Falha):
                fluxo.publicar(self.repo)
            # O arquivo foi retirado do HEAD, mas continua em um commit nunca enviado.
            fluxo.git(self.repo, "commit", "-m", mensagem_ensaio("Teste de material indevido"))
            fluxo.git(self.repo, "rm", "privado.txt")
            fluxo.git(self.repo, "commit", "-m", mensagem_ensaio("Retirar material indevido"))
            with self.assertRaises(fluxo.Falha):
                fluxo.publicar(self.repo)
            self.assertEqual(fluxo.remoto(self.repo), inicial)

    def test_referencia_quebrada_e_ausencia_de_mestre(self):
        (self.repo / "README.md").write_text("[etapa](DELL.md#ausente)\n", encoding="utf-8")
        with self.assertRaises(fluxo.Falha):
            fluxo.validar(fluxo.ler_checkout(self.repo))
        (self.repo / "README.md").write_text("# Exemplo\n", encoding="utf-8")
        (self.repo / "DELL.md").unlink()
        with self.assertRaises(fluxo.Falha):
            fluxo.validar(fluxo.ler_checkout(self.repo))

    def test_registro_na_mesma_edicao_dos_planos(self):
        with self.origem_de_ensaio():
            publicado = fluxo.publicar(self.repo, self.mensagem)
            for nome in fluxo.PLANOS_COM_REGISTRO:
                arquivo = self.repo / nome
                original = arquivo.read_bytes()
                arquivo.write_bytes(original + b"\nAjuste.\n")
                indice = fluxo.git(self.repo, "write-tree").stdout
                with self.assertRaisesRegex(fluxo.Falha, "REGISTRO.md"):
                    fluxo.publicar(self.repo)
                self.assertEqual(fluxo.git(self.repo, "write-tree").stdout, indice)
                self.assertEqual(fluxo.oid(self.repo, "HEAD"), publicado)
                self.assertEqual(arquivo.read_bytes(), original + b"\nAjuste.\n")
                arquivo.write_bytes(original)
            # Um commit manual deficiente continua detectável mesmo após outro adicionar o registro.
            self.registrar(self.repo, "Edição anterior.")
            publicado = fluxo.publicar(self.repo, self.mensagem)
            with (self.repo / "GUARDRAILS.md").open("a", encoding="utf-8") as doc:
                doc.write("\nRevisão do bloqueio.\n")
            fluxo.git(self.repo, "commit", "-am", mensagem_ensaio("Edição incompleta"))
            self.registrar(self.repo, "Registro tardio.")
            fluxo.git(self.repo, "commit", "-am", mensagem_ensaio("Registro em outra revisão"))
            with self.assertRaisesRegex(fluxo.Falha, "REGISTRO.md"):
                fluxo.publicar(self.repo)
            self.assertEqual(fluxo.remoto(self.repo), publicado)

    def test_fast_forward_preserva_arquivo_local_ignorado(self):
        with self.origem_de_ensaio():
            inicio = fluxo.publicar(self.repo, self.mensagem)
            outro = self.pasta / "outro"
            fluxo.git(self.pasta, "clone", str(self.remoto), str(outro))
            self.identidade(outro)
            (outro / ".gitattributes").write_text("*.md text\n", encoding="utf-8")
            fluxo.publicar(outro, self.mensagem)
            (self.repo / ".git/info/exclude").write_text(".gitattributes\n", encoding="utf-8")
            arquivo = self.repo / ".gitattributes"
            arquivo.write_text("cópia local\n", encoding="utf-8")
            with self.assertRaises(fluxo.Falha):
                fluxo.atualizar(self.repo)
            self.assertEqual(inicio, fluxo.oid(self.repo, "HEAD"))
            self.assertEqual("cópia local\n", arquivo.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
