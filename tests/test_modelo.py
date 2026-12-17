"""Testes do modelo (rode com: pytest).

O modelo é treinado aqui com poucos exemplos inventados, para o teste
ser rápido e não depender dos dados reais.
"""
from src.modelo import criar_modelo, prever

POSITIVAS = ["chegou rapido produto otimo", "adorei recomendo", "muito bom entrega rapida",
             "produto excelente recomendo", "otimo vendedor chegou antes do prazo"] * 3
NEGATIVAS = ["nao recebi o produto", "produto quebrado pessimo", "nao recomendo veio errado",
             "pessimo atendimento nao chegou", "produto com defeito horrivel"] * 3


def treinar_pequeno():
    modelo = criar_modelo()
    modelo.fit(POSITIVAS + NEGATIVAS, [0] * len(POSITIVAS) + [1] * len(NEGATIVAS))
    return modelo


def test_classifica_exemplos_obvios():
    resultado = prever(treinar_pequeno(), ["produto otimo recomendo", "nao recebi pessimo"])
    assert resultado[0]["classe"] == "positiva"
    assert resultado[1]["classe"] == "negativa"


def test_probabilidade_entre_0_e_1():
    for r in prever(treinar_pequeno(), ["qualquer texto"]):
        assert 0 <= r["prob_negativa"] <= 1
