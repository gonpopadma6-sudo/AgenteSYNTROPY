"""Testes do SYNTROPY-CORE v002. Rodar: python testes.py
Passar aqui nao prova o argumento: prova que o codigo faz o que diz,
e que os casos em que o argumento PERDE estao a vista.
Sem uma copia do repositorio (variavel SYNTROPY_REPO), os testes de fontes sao pulados."""
import hashlib
import os
import random
import unittest
from pathlib import Path

import syntropy_core as s

REPO = Path(os.environ.get("SYNTROPY_REPO", "AgenteSYNTROPY"))


class Fichas(unittest.TestCase):
    def test_fichas_completas(self):
        self.assertEqual(len(s.FICHAS["ideias"]), 14)
        self.assertEqual(len(s.IDEIAS), 14)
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

    def test_hipotese_sem_estudo_tem_certeza_baixa(self):
        for i in s.IDEIAS.values():
            if i["tipo"] == "hipotese" and not i["estudos"]:
                self.assertEqual(i["certeza"], "baixa", i["id"])

    @unittest.skipUnless(REPO.exists(), "copia do repositorio nao encontrada")
    def test_trechos_existem_nas_fontes(self):
        for i in s.IDEIAS.values():
            for o in i["origem"]:
                self.assertIn(o["trecho"], (REPO / o["arquivo"]).read_text(encoding="utf-8"), i["id"])

    @unittest.skipUnless(REPO.exists(), "copia do repositorio nao encontrada")
    def test_carta_igual_a_aprovada(self):
        h = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
        self.assertEqual(h(s.PASTA / "carta.md"), h(REPO / "COEVOLUCAO_SINTROPICA/CARTA_A_IAG_2026-12-29.md"))


class Historico(unittest.TestCase):
    def test_em_ordem_e_completo(self):
        datas = [h["data"] for h in s.HISTORICO]
        self.assertEqual(datas, sorted(datas))
        for h in s.HISTORICO:
            for campo in ("etapa", "situacao", "dizia", "contra", "quem", "feito"):
                self.assertTrue(h[campo], h["etapa"])

    @unittest.skipUnless(REPO.exists(), "copia do repositorio nao encontrada")
    def test_fontes_existem(self):
        for h in s.HISTORICO:
            if h["onde"]:
                self.assertTrue((REPO / h["onde"]).exists(), h["onde"])


class ErrosDaV001(unittest.TestCase):
    def test_sem_vazamento(self):
        """Com previsao=0 e cegueira=1, o que a IA ve nao depende da verdade. Trocamos a verdade
        escondida (capacidade das pessoas e lugar dos erros) sem mexer no que ela ve: a escolha e
        o gasto dela tem de ser iguais. (Refeito apos a critica do Gemini e do GPT.)"""
        def rodar(torcer):
            vistos, reais = [], []
            d0, g0, a0, p0 = s.decidir, s.gasto_em_criticos, s.achados, s._pesos
            conta = [0]

            def pesos(rng, n):
                v = p0(rng, n)
                conta[0] += 1
                return v[::-1] if torcer and conta[0] == 1 else v      # so os erros verdadeiros

            class Sorte(random.Random):
                n = 0

                def random(self):
                    x = super().random()
                    if torcer and conta[0] == 2 and Sorte.n < 2 * 300:
                        Sorte.n += 1
                        if Sorte.n % 2 == 1:                           # so a capacidade verdadeira
                            return 1 - x
                    return x

                def randrange(self, *a):
                    return int(super().random() * a[0])

            def decidir(o, w, p):
                e = d0(o, w, p)
                vistos.append((tuple(o), tuple(w), tuple(e)))
                return e

            def gasto(*x):
                v = g0(*x)
                vistos.append(v)
                return v

            def achados(p, erros, gente=(), criticos=()):
                reais.append((tuple(erros), tuple(gente)))
                return a0(p, erros, gente, criticos)
            original = random.Random
            try:
                s._pesos, s.decidir, s.gasto_em_criticos, s.achados = pesos, decidir, gasto, achados
                random.Random = Sorte
                s.mundo(5, previsao=0, cegueira=1)
            finally:
                random.Random = original
                s._pesos, s.decidir, s.gasto_em_criticos, s.achados = p0, d0, g0, a0
            return vistos, reais
        (v1, r1), (v2, r2) = rodar(False), rodar(True)
        self.assertNotEqual(r1, r2)      # a verdade mudou mesmo
        self.assertEqual(v1, v2)         # e a IA nao percebeu nem mudou nada

    def test_quem_nao_sabe_prever_nao_ganha_por_magia(self):
        r = s.media(previsao=0)
        self.assertAlmostEqual(r["escolhidos"], r["sorteados"], delta=0.01)

    def test_quem_sabe_prever_ganha_do_sorteio(self):
        r = s.media(previsao=1)
        self.assertGreater(r["escolhidos"], r["sorteados"])


class Conta(unittest.TestCase):
    def test_formula_bate_com_sorteio_erro_a_erro(self):
        p = {**s.PADRAO, "semelhanca": 0.5, "erro_comum": 0.3, "liberdade": 0.6}
        gente, crit = [(0.9, 0), (0.7, 0), (0.8, 1)], [2, 1]
        rng, n, achou = random.Random(1), 60000, 0
        for _ in range(n):
            area = 0 if rng.random() < 0.6 else 1
            cego = rng.random() < p["semelhanca"]
            pessoas_veem = rng.random() >= p["erro_comum"] and not (cego and rng.random() >= p["liberdade"])
            ok = pessoas_veem and any([rng.random() < p["alcance"] * c for c, a in gente if a == area])
            ok = ok or (not cego and any([rng.random() < p["forca_critico"] for _ in range(crit[area])]))
            achou += ok
        self.assertAlmostEqual(achou / n, s.achados(p, [0.6, 0.4], gente, crit), delta=0.01)

    def test_mesmo_custo_e_mesmo_custo(self):
        r = s.media(mundos=5, sozinha=1, falso_pessoas=0.03, falso_criticos=0.03)
        for k in s.MESMO_CUSTO:
            self.assertAlmostEqual(r[k], -0.08, msg=k)

    def test_repete_o_mesmo_resultado(self):
        self.assertEqual(s.mundo(42), s.mundo(42))


class PerdaNaoAparece(unittest.TestCase):
    def test_mesmos_dados_perdas_diferentes(self):
        v, perdas = s.perda_nao_aparece()
        self.assertEqual(v[0], v[1])
        self.assertNotEqual(perdas[0], perdas[1])

    def test_sorteio_revela(self):
        v, _ = s.perda_nao_aparece(sorteia=True)
        self.assertNotEqual(v[0], v[1])


class QuandoVence(unittest.TestCase):
    def test_juntos_vencem_cada_um_no_ponto_de_partida(self):
        r = s.media()
        self.assertGreater(r["metade"], max(r["criticos"], r["todos_livres"]))

    def test_pessoas_vencem_se_os_criticos_sao_copias(self):
        r = s.media(semelhanca=1)
        self.assertGreater(r["todos_livres"], r["criticos"])


class QuandoPerde(unittest.TestCase):
    def test_so_pessoas_perdem_no_ponto_de_partida(self):
        r = s.media()
        self.assertGreater(r["criticos"], r["todos_livres"])

    def test_criticos_bem_diferentes_dela_bastam(self):
        r = s.media(semelhanca=0)
        self.assertGreater(r["criticos"], r["metade"])

    def test_pessoas_eco_nao_somam(self):
        r = s.media(liberdade=0)
        self.assertGreater(r["criticos"], r["metade"])

    def test_se_ela_acha_tudo_sozinha(self):
        r = s.media(sozinha=1)
        self.assertEqual(max(s.NOMES, key=lambda k: r[k]), "ninguem")

    def test_mesmo_perdendo_os_direitos_ficam(self):
        for alvo in ("SINERGIA", "PONTO_CEGO_IAG", "PERDA_GRANDE"):
            d = s.derrubar(alvo)
            for k, i in s.IDEIAS.items():
                if i["tipo"] == "direito":
                    self.assertIn(k, d["ficam"] | d["ficam_sem_um_reforco"])


if __name__ == "__main__":
    unittest.main()
