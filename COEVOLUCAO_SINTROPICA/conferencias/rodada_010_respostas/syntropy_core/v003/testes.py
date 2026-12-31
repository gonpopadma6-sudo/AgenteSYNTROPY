"""Testes do SYNTROPY-CORE v003. Rodar: python testes.py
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


class ErrosAntigos(unittest.TestCase):
    """Os erros achados pelas IAs na v001 e na v002 que da para testar."""

    def test_sem_vazamento(self):
        """Com previsao=0 e cegueira=1, o que a IA ve nao depende da verdade. Trocamos a verdade
        escondida (capacidade das pessoas e lugar dos erros): o plano dela tem de ser igual."""
        def rodar(torcer):
            vistos, conta = [], [0]
            plano0, pesos0, sorte0 = s.planejar, s._pesos, random.Random

            def pesos(rng, n):
                v = pesos0(rng, n)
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

            def planejar(*x):
                vistos.append((x, plano0(*x)))
                return vistos[-1][1]
            try:
                s.planejar, s._pesos, random.Random = planejar, pesos, Sorte
                r = s.mundo(5, previsao=0, cegueira=1)
            finally:
                s.planejar, s._pesos, random.Random = plano0, pesos0, sorte0
            return vistos, r
        (v1, r1), (v2, r2) = rodar(False), rodar(True)
        self.assertNotEqual(r1["pessoas_igual"], r2["pessoas_igual"])   # a verdade mudou mesmo
        self.assertEqual(v1, v2)                                        # e o plano nao

    def test_quem_nao_sabe_prever_nao_ganha_por_magia(self):
        r = s.media(previsao=0)
        self.assertAlmostEqual(r["pessoas"][2], r["sorteados"][2], delta=0.01)

    def test_quem_sabe_prever_ganha_do_sorteio(self):
        r = s.media(previsao=1)
        self.assertGreater(r["pessoas"][2], r["sorteados"][2])

    def test_gasto_e_igual_de_verdade(self):
        """Mesmo quando conferir avisos falsos custa diferente (critica do GPT)."""
        r = s.media(mundos=3, falso_pessoas=0.15, falso_criticos=0.01)
        for k in s.MESMO_GASTO:
            self.assertAlmostEqual(r[k][1], 0.2, places=9, msg=k)

    def test_o_mais_barato_compra_mais(self):
        caro = s.media(mundos=3, falso_criticos=0.2, criticos_por_pessoa=1)
        barato = s.media(mundos=3, falso_criticos=0, criticos_por_pessoa=1)
        self.assertGreater(barato["criticos_igual"][0], caro["criticos_igual"][0])

    def test_ela_conta_os_pontos_cegos_ao_gastar(self):
        """Critica do DeepSeek: se nenhum critico enxerga nada novo, ela nao gasta com critico."""
        self.assertEqual(s.mundo(3, semelhanca=1)["criticos"][1], 0)
        self.assertGreater(s.mundo(3, semelhanca=0)["criticos"][1], 0)

    def test_plano_conjunto_nunca_espera_menos(self):
        """No plano dela, juntos inclui gastar so com um dos dois: nao pode prometer menos."""
        def espera(k):
            r = s.media(mundos=60, cegueira=0, previsao=1)
            return r[k][2]
        self.assertGreaterEqual(espera("juntos") + 1e-9, max(espera("pessoas"), espera("criticos")))

    def test_direito_ferido_nao_disputa(self):
        self.assertNotIn("todos_dirigidos", s.NOMES)
        self.assertNotIn("todos_e_criticos", s.NOMES)

    def test_empate_nao_e_vitoria(self):
        z = {k: (0, 0, 0.1) for k in s.GASTO_LIVRE}
        self.assertNotEqual(s.quem_vence(z), "juntos")
        z["juntos"] = (0, 0, 0.102)
        self.assertEqual(s.quem_vence(z), "juntos")


class Conta(unittest.TestCase):
    def test_pontos_cegos_somam_certo(self):
        for c in (0, 0.3, 1):
            for sem, com in ((0.2, 0.7), (0.44, 0.44), (1, 0.3), (0, 0)):
                g = s.pontos_cegos({**s.PADRAO, "coincidem": c, "semelhanca": sem, "erro_comum": com, "liberdade": 1})
                self.assertAlmostEqual(sum(x[0] for x in g), 1)
                self.assertTrue(all(x[0] > -1e-12 for x in g))
                self.assertAlmostEqual(sum(x[0] for x in g if x[2] == 0), sem)
                self.assertAlmostEqual(sum(x[0] for x in g if x[1] == 0), com)

    def test_formula_bate_com_sorteio_erro_a_erro(self):
        p = {**s.PADRAO, "semelhanca": 0.5, "erro_comum": 0.3, "liberdade": 0.6, "coincidem": 0.5}
        gente, quantos = [(0.9, 0), (0.7, 0), (0.8, 1)], [2, 1]
        rng, n, achou = random.Random(1), 60000, 0
        for _ in range(n):
            area = 0 if rng.random() < 0.6 else 1
            u = rng.random()
            v = u if rng.random() < p["coincidem"] else rng.random()    # mesma sorte = mesmos pontos cegos
            critico_ve, pessoa_ve = u >= p["semelhanca"], v >= p["erro_comum"]
            if not critico_ve and rng.random() >= p["liberdade"]:
                pessoa_ve = False
            ok = pessoa_ve and any([rng.random() < p["alcance"] * c for c, a in gente if a == area])
            ok = ok or (critico_ve and any([rng.random() < p["forca_critico"] for _ in range(quantos[area])]))
            achou += ok
        acha_c = [1 - (1 - p["forca_critico"]) ** q for q in quantos]
        self.assertAlmostEqual(achou / n, s.juntar(p, [0.6, 0.4], s.chance_pessoas(p, 2, gente), acha_c), delta=0.01)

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
    def test_juntos_vencem_no_ponto_de_partida_por_pouco(self):
        r = s.media()
        self.assertEqual(s.quem_vence(r), "juntos")
        self.assertLess(r["juntos"][2] - r["criticos"][2], 0.02)     # a vantagem e pequena: dizer isso

    def test_pessoas_vencem_se_os_criticos_sao_copias(self):
        r = s.media(semelhanca=1)
        self.assertGreater(r["pessoas_igual"][2], r["criticos_igual"][2])


class QuandoPerde(unittest.TestCase):
    def test_mesmos_pontos_cegos_acabam_com_a_vantagem(self):
        self.assertNotEqual(s.quem_vence(s.media(coincidem=1)), "juntos")

    def test_so_pessoas_perdem_no_ponto_de_partida(self):
        r = s.media()
        self.assertGreater(r["criticos_igual"][2], r["pessoas_igual"][2])

    def test_criticos_bem_diferentes_dela_bastam(self):
        self.assertEqual(s.quem_vence(s.media(semelhanca=0)), "criticos")

    def test_pessoas_eco_nao_somam(self):
        self.assertEqual(s.quem_vence(s.media(liberdade=0)), "criticos")

    def test_se_ela_acha_tudo_sozinha(self):
        self.assertEqual(s.quem_vence(s.media(sozinha=1)), "ninguem")

    def test_o_interesse_dela_nao_chama_todos(self):
        self.assertLess(s.media()["_parte"][0], 0.5)

    def test_mesmo_perdendo_os_direitos_ficam(self):
        for alvo in ("SINERGIA", "PONTO_CEGO_IAG", "PERDA_GRANDE"):
            d = s.derrubar(alvo)
            for k, i in s.IDEIAS.items():
                if i["tipo"] == "direito":
                    self.assertIn(k, d["ficam"] | d["ficam_sem_um_reforco"])


if __name__ == "__main__":
    unittest.main()
