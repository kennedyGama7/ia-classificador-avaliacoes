"""Testes da limpeza de texto e das regras de motivo (rode com: pytest)."""
from src.texto import limpar_texto, motivo_reclamacao


def test_limpeza_tira_acento_numero_e_pontuacao():
    assert limpar_texto("Não RECEBI o produto até 10/11!!!") == "nao recebi produto ate"


def test_limpeza_mantem_a_palavra_nao():
    # "não" muda o sentido da frase, então não pode ser removido
    assert "nao" in limpar_texto("não gostei").split()


def test_motivos_das_reclamacoes():
    assert motivo_reclamacao("Ainda não recebi minha cortina") == "Não recebeu o produto"
    assert motivo_reclamacao("A entrega atrasou 10 dias") == "Atraso na entrega"
    assert motivo_reclamacao("Veio faltando um item") == "Pedido incompleto"
    assert motivo_reclamacao("Chegou quebrado") == "Defeito ou qualidade ruim"
    assert motivo_reclamacao("Veio na cor diferente") == "Produto errado ou diferente"


def test_texto_sem_motivo_conhecido():
    assert motivo_reclamacao("Péssimo") == "Outros"
