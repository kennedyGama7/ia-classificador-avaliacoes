"""
Classifica avaliações novas com o modelo treinado.

Uso:
    python prever.py "O produto chegou quebrado e ninguém responde"
    python prever.py "Entrega rápida, recomendo!" "Ainda não recebi meu pedido"
"""
import sys

import joblib

from src.modelo import prever
from src.texto import motivo_reclamacao

if len(sys.argv) < 2:
    print(__doc__)
    sys.exit(1)

modelo = joblib.load("modelo/classificador.joblib")
for r in prever(modelo, sys.argv[1:]):
    linha = f"[{r['classe'].upper():8}] {r['prob_negativa']:.0%} de chance de ser negativa | {r['texto']}"
    if r["classe"] == "negativa":
        linha += f"\n           motivo provável: {motivo_reclamacao(r['texto'])}"
    print(linha)
