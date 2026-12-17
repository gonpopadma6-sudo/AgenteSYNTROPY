# -*- coding: utf-8 -*-
"""Fermi estimates (v0.3): how many humans solve problems, how fast problems arise,
and why the supply of problems is infinite. Every input is cited; every output is arithmetic."""
import math, json
fontes = {
 "pesquisadores_por_milhao_2022": (1420, "UNESCO UIS, SDG 9.5 data release Feb 2025"),
 "pesquisadores_2018": (8.854e6, "UNESCO Science Report figures"),
 "crescimento_pesquisadores_2014_2018": (0.137, "UNESCO Science Report figures"),
 "crescimento_ciencia_ano": (0.041, "Bornmann, Haunschild & Mutz 2021, HSSC 8"),
 "queda_produtividade_pesquisa_ano": (0.05, "Bloom, Jones, Van Reenen & Webb 2020, AER (>5%/yr)"),
 "einsteins_perdidos_fator": (4.0, "Bell, Chetty et al. 2019, QJE"),
 "pisa_criatividade_nivel3_ocde": (0.78, "OECD PISA 2022 Vol. III"),
 "pisa_criatividade_nivel4_ocde": (0.50, "OECD PISA 2022 Vol. III"),
 "eventos_doencas_emergentes_1940_2004": (335, "Jones et al. 2008, Nature 451"),
 "populacao_2026": (8.2e9, "UN WPP 2024 (approx.)"),
}
v = {k: x[0] for k, x in fontes.items()}
R = {}
R["pesquisadores_2026_est"] = v["pesquisadores_por_milhao_2022"] * 1e-6 * v["populacao_2026"]
R["fracao_humanidade_pesquisa"] = R["pesquisadores_2026_est"] / v["populacao_2026"]
R["crescimento_pesquisadores_ano"] = (1 + v["crescimento_pesquisadores_2014_2018"]) ** 0.25 - 1
R["pesquisadores_se_talento_igual"] = R["pesquisadores_2026_est"] * v["einsteins_perdidos_fator"]
R["dobra_fronteira_anos"] = math.log(2) / math.log(1 + v["crescimento_ciencia_ano"])
R["fronteira_2076_vezes_2026"] = (1 + v["crescimento_ciencia_ano"]) ** 50
R["eventos_doencas_por_ano_media"] = v["eventos_doencas_emergentes_1940_2004"] / 64
# Bloom: to keep the pace of ideas, research effort must grow at the rate productivity falls
R["deficit_esforco_ano"] = v["queda_produtividade_pesquisa_ano"] - R["crescimento_pesquisadores_ano"]
R["ritmo_2076_sem_novos_solucionadores"] = (1 - R["deficit_esforco_ano"]) ** 50
R["anos_de_ritmo_comprados_por_x4"] = math.log(v["einsteins_perdidos_fator"]) / R["deficit_esforco_ano"]
R["criativos_cotidianos_faixa_bilhoes"] = [0.25 * v["populacao_2026"] / 1e9, v["pisa_criatividade_nivel4_ocde"] * v["populacao_2026"] / 1e9]
# Infinity (Weitzman 1998): n ideas -> 2^n - n - 1 possible combinations
R["combinacoes_10_ideias"] = 2 ** 10 - 11
R["combinacoes_100_ideias"] = float(2 ** 100 - 101)
if __name__ == "__main__":
    print(json.dumps({"fontes": fontes, "resultados": R}, ensure_ascii=False, indent=1))
