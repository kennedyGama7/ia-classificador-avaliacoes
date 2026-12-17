"""Baixa as avaliações públicas da Olist para dados/ (fonte: Kaggle, licença CC BY-NC-SA 4.0)."""
from pathlib import Path
import urllib.request

URL = ("https://raw.githubusercontent.com/Athospd/work-at-olist-data/master/"
       "datasets/olist_order_reviews_dataset.csv")
destino = Path(__file__).parent / "dados" / "olist_order_reviews_dataset.csv"
destino.parent.mkdir(exist_ok=True)
if not destino.exists():
    print("baixando avaliações...")
    urllib.request.urlretrieve(URL, destino)
print("Pronto! Agora rode: python treinar_modelo.py")
