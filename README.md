# 🤖 IA que lê avaliações de clientes: positivo, negativo e o motivo

Projeto de **NLP (processamento de linguagem natural)** com **scikit-learn**: um modelo que lê comentários de clientes de e-commerce em português, diz se a avaliação é **negativa ou positiva** e aponta o **motivo da reclamação**.

📓 **[Ver o notebook completo](classificador_avaliacoes.ipynb)**

```text
$ python prever.py "Ainda não recebi meu pedido" "Entrega rápida, recomendo!"
[NEGATIVA] 98% de chance de ser negativa | Ainda não recebi meu pedido
           motivo provável: Não recebeu o produto
[POSITIVA] 1% de chance de ser negativa | Entrega rápida, recomendo!
```

## 🎯 Problema

Um e-commerce recebe milhares de comentários e ninguém consegue ler todos. Este projeto **tria automaticamente** os insatisfeitos para o time agir rápido e mostra **por que** eles reclamam.

## 📈 Resultados (em ~7.600 comentários que o modelo nunca viu)

| Métrica | Resultado |
|---|---|
| Acurácia | **92,4%** (um "chute" que diz sempre "positiva" acertaria 70,0%) |
| Recall da classe negativa | **94,6%**: encontra quase todos os clientes insatisfeitos |
| Precisão da classe negativa | 82,7% |
| F1 da classe negativa | 0,882 |

![Matriz de confusão](imagens/matriz_confusao.png)

## 🔍 O que o modelo aprendeu

O modelo é **explicável**: dá para ver o peso de cada palavra. "nao", "nao recomendo", "nao recebi" e "aguardando" puxam para negativa; "recomendo", "excelente", "antes" (do prazo) e "rapida" puxam para positiva.

![Palavras importantes](imagens/palavras_importantes.png)

## 💬 Por que os clientes reclamam

![Motivos](imagens/motivos_reclamacoes.png)

- **Problemas de entrega** (não recebeu + atraso) somam **39%** das reclamações, de longe o maior motivo identificado. Isso confirma a [análise de dados](https://github.com/kennedyGama7/analise-ecommerce-brasil) que mostrou a nota caindo com a demora na entrega.
- **Limitação:** 37% das reclamações caem em "Outros", porque as regras de palavras-chave não cobrem todos os textos. Um próximo passo é usar um modelo de linguagem para classificar esses casos.

## 🧠 Como funciona

1. **Rótulos:** a nota do próprio cliente vira o "gabarito". Notas 1–2 = negativa, 4–5 = positiva, 3 fica de fora por ser ambígua.
2. **Limpeza:** minúsculas, sem acento, sem números e sem palavras muito comuns. A palavra **"não" é mantida de propósito**, porque muda o sentido da frase.
3. **TF-IDF com palavras e pares de palavras:** transforma cada texto em números e captura expressões como "nao recebi".
4. **Regressão Logística** com `class_weight="balanced"`: compensa haver mais avaliações positivas que negativas.
5. **Avaliação honesta:** divisão 80/20 estratificada, comparação com um modelo "bobo" e análise dos erros no notebook.

## 🧰 Tecnologias

`Python` · `scikit-learn` (TF-IDF, Regressão Logística, métricas) · `Pandas` · `Matplotlib` · `joblib` · `pytest`

## ▶️ Como rodar

```bash
pip install -r requirements.txt
python prever.py "O produto chegou quebrado"   # usa o modelo já treinado (modelo/)

# para treinar de novo a partir dos dados:
python baixar_dados.py
python treinar_modelo.py
```

## ✅ Testes

```bash
pytest
```

Testam a limpeza de texto (inclusive que o "não" é mantido), as regras de motivo e o modelo com exemplos óbvios.

## 📁 Estrutura

```
├── classificador_avaliacoes.ipynb  # análise completa e comentada
├── src/texto.py                    # limpeza de texto e regras de motivo
├── src/modelo.py                   # pipeline TF-IDF + Regressão Logística
├── treinar_modelo.py               # treina, avalia e salva o modelo
├── prever.py                       # usa o modelo em frases novas
├── modelo/classificador.joblib     # modelo treinado (234 KB)
└── tests/
```

## 📚 Dados

Avaliações do [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle, CC BY-NC-SA 4.0).

---

Feito por **[João Kennedy Gama](https://www.linkedin.com/in/jo%C3%A3o-kennedy-gama/)**
