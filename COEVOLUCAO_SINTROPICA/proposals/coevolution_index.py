# -*- coding: utf-8 -*-
"""
PROPOSTA (ainda nao integrada) — src/kernel/coevolution_index.py
Indice de Retorno Sintropico (IRS) do projeto SYNTROPY.

IRS = novidade validada gerada pela pessoa / computacao gasta com ela.
Liga o Motor IKIGAI (s), o PID de andaimes (alpha) e a ZK Proof of Insight (Qh)
ao Modelo de Coevolucao Sintropica (simulacao_coevolucao.py).
"""
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class SessaoRegistro:
    tokens_ia: int                # computacao gasta (proxy)
    turnos_andaime: int           # perguntas socraticas, dicas, andaimes
    turnos_resposta_pronta: int   # IA entregou a solucao
    insights_validados: int       # aprovados pela ZK Proof of Insight
    distancia_semantica: float    # 0..1, quao diferente e do que a rede ja tem
    resolveu_sozinho_depois: bool # teste sem IA (atrofia vs. crescimento)

@dataclass
class IndiceCoevolucao:
    sessoes: list = field(default_factory=list)

    def registrar(self, s: SessaoRegistro):
        self.sessoes.append(s)

    def alpha(self) -> float:
        """Parte do esforco que DESENVOLVE a pessoa (modelo: alpha)."""
        a = sum(s.turnos_andaime for s in self.sessoes)
        b = sum(s.turnos_resposta_pronta for s in self.sessoes)
        return a / (a + b) if a + b else 0.0

    def autonomia(self) -> float:
        """Proxy de s (potencial realizado): resolve sozinho depois?"""
        if not self.sessoes:
            return 0.0
        return sum(s.resolveu_sozinho_depois for s in self.sessoes) / len(self.sessoes)

    def novidade(self) -> float:
        """Proxy de Qh: insights validados ponderados pela diversidade."""
        return sum(s.insights_validados * s.distancia_semantica for s in self.sessoes)

    def irs(self) -> float:
        """Indice de Retorno Sintropico: novidade por milhao de tokens."""
        tokens = sum(s.tokens_ia for s in self.sessoes)
        return self.novidade() / (tokens / 1e6) if tokens else 0.0

    def alerta(self) -> Optional[str]:
        """Mesma regra do SOUL.md: tarefa feita sem crescimento = falha entropica."""
        if self.alpha() < 0.3 and self.autonomia() < 0.5:
            return "Risco de atrofia: mais andaimes, menos respostas prontas."
        return None
