"""
Treina o classificador de avaliações e salva em modelo/classificador.joblib.

Rótulos: notas 1 e 2 = negativa | notas 4 e 5 = positiva | nota 3 (neutra) fica de fora.
Uso: python treinar_modelo.py
"""
from pathlib import Path

import joblib
import pandas as pd
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split

from src.modelo import criar_modelo


def carregar_avaliacoes(caminho="dados/olist_order_reviews_dataset.csv") -> pd.DataFrame:
    df = pd.read_csv(caminho, usecols=["review_score", "review_comment_message"])
    df = df.dropna(subset=["review_comment_message"])
    df = df[df["review_score"] != 3].copy()
    df["negativa"] = (df["review_score"] <= 2).astype(int)
    return df


if __name__ == "__main__":
    dados = carregar_avaliacoes()
    # 80% para treinar, 20% para testar. stratify mantém a mesma proporção de negativas nos dois.
    x_treino, x_teste, y_treino, y_teste = train_test_split(
        dados["review_comment_message"], dados["negativa"],
        test_size=0.2, random_state=42, stratify=dados["negativa"])

    modelo = criar_modelo()
    modelo.fit(x_treino, y_treino)

    print(classification_report(y_teste, modelo.predict(x_teste), target_names=["positiva", "negativa"], digits=3))

    Path("modelo").mkdir(exist_ok=True)
    joblib.dump(modelo, "modelo/classificador.joblib", compress=3)
    print("Modelo salvo em modelo/classificador.joblib")
