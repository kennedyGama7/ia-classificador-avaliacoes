"""Funções de texto: limpeza e identificação do motivo de uma reclamação."""
import re
import unicodedata

# Palavras muito comuns que não ajudam a separar positivo de negativo.
# ATENÇÃO: "não" fica de FORA desta lista de propósito: "não recebi" e
# "recebi" significam coisas opostas, então o modelo precisa ver o "não".
STOPWORDS = {
    "a", "o", "as", "os", "de", "da", "do", "das", "dos", "e", "em", "no", "na",
    "nos", "nas", "um", "uma", "uns", "umas", "que", "para", "pra", "por", "com",
    "se", "ao", "aos", "eu", "me", "meu", "minha", "foi", "era", "ser", "esta",
    "este", "isso", "isto", "ja", "mas", "ou", "como", "mais", "tambem", "pelo",
    "pela", "sao", "tem", "ter", "estou", "ele", "ela", "lhe", "so",
}


def remover_acentos(texto: str) -> str:
    """'não chegou' -> 'nao chegou' (para 'não' e 'nao' contarem como a mesma palavra)."""
    normalizado = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in normalizado if not unicodedata.combining(c))


def limpar_texto(texto: str) -> str:
    """Deixa o texto padronizado para o modelo: minúsculas, sem acento, sem números e pontuação."""
    texto = remover_acentos(str(texto).lower())
    texto = re.sub(r"[^a-z\s]", " ", texto)          # tira números e pontuação
    palavras = [p for p in texto.split() if p not in STOPWORDS and len(p) > 1]
    return " ".join(palavras)


# Regras simples (palavras-chave) para o MOTIVO da reclamação.
# A ordem importa: a primeira regra que bater é a escolhida.
MOTIVOS = [
    ("Não recebeu o produto", ["nao recebi", "nao chegou", "ainda nao", "aguardando", "nao foi entregue", "nada ate agora"]),
    ("Atraso na entrega", ["atraso", "atrasou", "atrasad", "demor", "prazo"]),
    ("Pedido incompleto", ["faltando", "falta", "so recebi", "veio apenas", "incomplet", "apenas um", "somente um"]),
    ("Produto errado ou diferente", ["errad", "diferente", "outro produto", "nao era", "trocad", "cor diferente"]),
    ("Defeito ou qualidade ruim", ["defeito", "quebrad", "danificad", "nao funciona", "parou de funcionar", "qualidade", "pessima qualidade", "estragad", "rasgad"]),
    ("Atendimento", ["atendimento", "contato", "resposta", "nao respondem", "sem retorno", "reclamacao"]),
]


def motivo_reclamacao(texto: str) -> str:
    """Devolve o motivo principal de uma reclamação, ou 'Outros'."""
    limpo = remover_acentos(str(texto).lower())
    for motivo, palavras_chave in MOTIVOS:
        if any(chave in limpo for chave in palavras_chave):
            return motivo
    return "Outros"
