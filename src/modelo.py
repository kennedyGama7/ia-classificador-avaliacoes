"""O modelo de machine learning: transforma texto em números e aprende a classificar."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from src.texto import limpar_texto

ROTULOS = {0: "positiva", 1: "negativa"}


def criar_modelo() -> Pipeline:
    """
    Pipeline = etapas em sequência:
    1. TfidfVectorizer: transforma cada avaliação num vetor de números,
       dando peso maior às palavras e pares de palavras (ex.: "nao recebi")
       que são importantes naquele texto e raras no resto.
    2. LogisticRegression: aprende quais palavras puxam para "negativa"
       e quais puxam para "positiva".
       class_weight="balanced" compensa haver mais avaliações positivas.
    """
    return Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=limpar_texto, ngram_range=(1, 2), min_df=3, sublinear_tf=True)),
        ("classificador", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])


def prever(modelo: Pipeline, textos: list[str]) -> list[dict]:
    """Classifica textos novos e devolve a classe e a probabilidade de ser negativa."""
    probabilidades = modelo.predict_proba(textos)[:, 1]
    return [
        {"texto": t, "classe": ROTULOS[int(p >= 0.5)], "prob_negativa": round(float(p), 3)}
        for t, p in zip(textos, probabilidades)
    ]
