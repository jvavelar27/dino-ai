"""Testes da persistência do recorde (src/dados.py).

Usam `tmp_path`, uma pasta temporária que o pytest cria e apaga sozinho: assim os
testes nunca mexem no `data/recorde.txt` verdadeiro do jogo.
"""
from src.dados import carregar_recorde, salvar_recorde


def test_salvar_e_carregar_recorde(tmp_path):
    arquivo = tmp_path / "recorde.txt"
    salvar_recorde(arquivo, 42)
    assert carregar_recorde(arquivo) == 42


def test_carregar_arquivo_inexistente_devolve_zero(tmp_path):
    assert carregar_recorde(tmp_path / "nao_existe.txt") == 0


def test_carregar_arquivo_vazio_devolve_zero(tmp_path):
    arquivo = tmp_path / "recorde.txt"
    arquivo.write_text("", encoding="utf-8")
    assert carregar_recorde(arquivo) == 0


def test_carregar_conteudo_invalido_devolve_zero(tmp_path):
    arquivo = tmp_path / "recorde.txt"
    arquivo.write_text("abc", encoding="utf-8")
    assert carregar_recorde(arquivo) == 0


def test_carregar_valor_negativo_devolve_zero(tmp_path):
    arquivo = tmp_path / "recorde.txt"
    arquivo.write_text("-5", encoding="utf-8")
    assert carregar_recorde(arquivo) == 0


def test_salvar_cria_a_pasta_se_nao_existir(tmp_path):
    arquivo = tmp_path / "data" / "recorde.txt"
    salvar_recorde(arquivo, 7)
    assert carregar_recorde(arquivo) == 7
