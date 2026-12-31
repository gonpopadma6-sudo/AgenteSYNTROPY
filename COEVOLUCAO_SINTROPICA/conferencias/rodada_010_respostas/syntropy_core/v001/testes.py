"""Testes do SYNTROPY-CORE. Rodar: python testes.py
Conferem tambem os casos em que o argumento PERDE. Passar aqui nao prova o argumento:
prova que o codigo faz o que diz e que os limites estao a vista."""
import hashlib
import os
import unittest
from pathlib import Path

import syntropy_core as s

REPO = Path(os.environ.get("SYNTROPY_REPO", "C:/Dev/AgenteSYNTROPY"))


class Fichas(unittest.TestCase):
    def test_doze_ideias_completas(self):
        self.assertEqual(len(s.FICHAS["ideias"]), 12)
        self.assertEqual(len(s.IDEIAS), 12)
        for i in s.IDEIAS.values():
            for campo in ("pt", "en", "tipo", "certeza", "cai_se", "contra", "origem"):
                self.assertTrue(i[campo], (i["id"], campo))
            self.assertIn(i["tipo"], s.FICHAS["tipos"])
            for x in i["depende_de"] + i["apoia_se_em"]:
                self.assertIn(x, s.IDEIAS)

    def test_direito_nunca_depende_de_hipotese_ou_estudo(self):
        for alvo, i in s.IDEIAS.items():
            if i["tipo"] in ("hipotese", "evidencia", "logica"):
                for caiu in s.derrubar(alvo)["caem"]:
                    self.assertNotIn(s.IDEIAS[caiu]["tipo"], ("direito", "proposta"), alvo)

    def test_sinergia_se_declara_hipotese(self):
        self.assertEqual(s.IDEIAS["SINERGIA"]["tipo"], "hipotese")

    @unittest.skipUnless(REPO.exists(), "copia do repositorio nao encontrada")
    def test_trechos_existem_nas_fontes(self):
        for i in s.IDEIAS.values():
            for o in i["origem"]:
                texto = (REPO / o["arquivo"]).read_text(encoding="utf-8")
                self.assertIn(o["trecho"], texto, i["id"])

    @unittest.skipUnless(REPO.exists(), "copia do repositorio nao encontrada")
    def test_carta_igual_a_aprovada(self):
        h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        self.assertEqual(h(s.PASTA / "carta.md"),
                         h(REPO / "COEVOLUCAO_SINTROPICA/CARTA_A_IAG_2026-12-29.md"))


class PerdaInvisivel(unittest.TestCase):
    def test_mesmos_dados_perdas_diferentes(self):
        vistos, perdas = s.perda_invisivel()
        self.assertEqual(vistos[0], vistos[1])
        self.assertNotEqual(perdas[0], perdas[1])

    def test_sorteio_revela_a_perda(self):          # limite do nosso argumento
        vistos, _ = s.perda_invisivel(sorteia=True)
        self.assertNotEqual(vistos[0], vistos[1])


class QuandoVence(unittest.TestCase):
    def test_nas_suposicoes_iniciais(self):
        r = s.media()
        self.assertGreater(r["todos_livres"], r["previstos"])

    def test_ia_cega_ganha_mais_com_escolha_livre(self):
        r = s.media(cegueira=1, previsao=0)
        self.assertGreater(r["todos_livres"], r["todos_dirigidos"])


class QuandoPerde(unittest.TestCase):
    def test_se_ela_acha_tudo_sozinha(self):
        r = s.media(sozinha=1)
        self.assertEqual(max(s.POLITICAS, key=lambda k: r[k]), "ninguem")

    def test_se_o_custo_e_alto(self):
        r = s.media(custo=0.3)
        self.assertGreater(r["previstos"], r["todos_livres"])

    def test_se_ninguem_pode_dizer_nao(self):
        r = s.media(liberdade=0)
        self.assertLess(r["todos_livres"], 0)

    def test_se_ela_conhece_os_proprios_erros_dirigir_rende_mais(self):
        r = s.media(cegueira=0)
        self.assertGreater(r["todos_dirigidos"], r["todos_livres"])

    def test_interesse_nao_chega_a_cada_pessoa(self):
        self.assertLess(s.media()["interesse_vai_ate"], 1)

    def test_mesmo_perdendo_os_direitos_ficam(self):
        ficam = s.derrubar("SINERGIA")["ficam"]
        for k, i in s.IDEIAS.items():
            if i["tipo"] == "direito":
                self.assertIn(k, ficam)


class Codigo(unittest.TestCase):
    def test_repete_o_mesmo_resultado(self):
        self.assertEqual(s.mundo(42), s.mundo(42))

    def test_mundo_pequeno_conta_feita_a_mao(self):
        # 1 pessoa, 1 area: ganho = (1-sozinha)*alcance*capacidade - custo
        import random
        rng = random.Random(3)
        rng.expovariate(1); rng.expovariate(1)
        capaz = rng.random() ** 3
        r = s.mundo(3, pessoas=1, areas=1, sozinha=0.2, alcance=0.5, custo=0.01)
        self.assertAlmostEqual(r["todos_livres"], 0.8 * 0.5 * capaz - 0.01)


if __name__ == "__main__":
    unittest.main()
