"""Testes das entidades (src/entidades.py): Dino e Obstaculo.

Seções do arquivo: Dino (pulo e agachar), Obstaculo (movimento) e as regras de
colisão, que são o motivo de existirem as ações "pular" e "abaixar":
    cacto   -> só o pulo livra;
    pássaro -> só abaixar livra (em pé, o dino bate nele).
"""
from src.config import (
    ACAO_PULAR,
    DINO_ALTURA_ABAIXADO,
    DINO_ALTURA_EM_PE,
    LARGURA_TELA,
    TIPO_CACTO,
    TIPO_PASSARO,
    Y_CHAO,
)
from src.entidades import Dino, Obstaculo


# --- Dino --------------------------------------------------------------------

def test_dino_comeca_no_chao():
    dino = Dino()
    assert dino.no_chao()
    assert dino.rect.bottom == Y_CHAO


def test_dino_pula_e_sai_do_chao():
    dino = Dino()
    dino.pular()
    dino.atualizar(abaixar=False)
    assert not dino.no_chao()
    assert dino.rect.bottom < Y_CHAO


def test_dino_volta_ao_chao_depois_do_pulo():
    dino = Dino()
    dino.pular()
    for _ in range(100):                 # tempo de sobra para o pulo terminar
        dino.atualizar(abaixar=False)
    assert dino.no_chao()


def test_dino_nao_pula_no_ar():
    dino = Dino()
    dino.pular()
    dino.atualizar(abaixar=False)
    velocidade_no_ar = dino.vel_y
    dino.pular()                         # tentativa de pulo duplo
    assert dino.vel_y == velocidade_no_ar


def test_dino_abaixa_no_chao_e_fica_menor():
    dino = Dino()
    dino.atualizar(abaixar=True)
    assert dino.abaixado
    assert dino.rect.height == DINO_ALTURA_ABAIXADO
    assert dino.rect.bottom == Y_CHAO


def test_dino_levanta_ao_soltar_a_tecla():
    dino = Dino()
    dino.atualizar(abaixar=True)
    dino.atualizar(abaixar=False)
    assert not dino.abaixado
    assert dino.rect.height == DINO_ALTURA_EM_PE


def test_dino_nao_abaixa_no_ar():
    dino = Dino()
    dino.pular()
    dino.atualizar(abaixar=True)
    assert not dino.abaixado


# --- Obstaculo ---------------------------------------------------------------

def test_obstaculo_nasce_na_borda_direita():
    obstaculo = Obstaculo(TIPO_CACTO, ACAO_PULAR)
    assert obstaculo.rect.left == LARGURA_TELA


def test_cacto_fica_no_chao():
    assert Obstaculo(TIPO_CACTO, ACAO_PULAR).rect.bottom == Y_CHAO


def test_passaro_voa_acima_do_chao():
    assert Obstaculo(TIPO_PASSARO, ACAO_PULAR).rect.bottom < Y_CHAO


def test_obstaculo_anda_para_a_esquerda():
    obstaculo = Obstaculo(TIPO_CACTO, ACAO_PULAR)
    obstaculo.atualizar(velocidade=10)
    assert obstaculo.rect.left == LARGURA_TELA - 10


def test_obstaculo_sai_da_tela():
    obstaculo = Obstaculo(TIPO_CACTO, ACAO_PULAR)
    assert not obstaculo.saiu_da_tela()
    obstaculo.x = -obstaculo.rect.width - 1
    obstaculo.atualizar(velocidade=0)
    assert obstaculo.saiu_da_tela()


# --- Regras de colisão (a razão de existirem "pular" e "abaixar") ------------

def _colocar_sobre_o_dino(obstaculo, dino):
    """Posiciona o obstáculo exatamente na frente do dino."""
    obstaculo.x = dino.rect.left
    obstaculo.atualizar(velocidade=0)


def test_dino_em_pe_colide_com_cacto():
    dino, cacto = Dino(), Obstaculo(TIPO_CACTO, ACAO_PULAR)
    _colocar_sobre_o_dino(cacto, dino)
    assert dino.rect.colliderect(cacto.rect)


def test_dino_pulando_passa_por_cima_do_cacto():
    dino, cacto = Dino(), Obstaculo(TIPO_CACTO, ACAO_PULAR)
    dino.pular()
    for _ in range(15):                  # sobe até perto do topo do pulo
        dino.atualizar(abaixar=False)
    _colocar_sobre_o_dino(cacto, dino)
    assert not dino.rect.colliderect(cacto.rect)


def test_dino_em_pe_colide_com_passaro():
    dino, passaro = Dino(), Obstaculo(TIPO_PASSARO, ACAO_PULAR)
    dino.atualizar(abaixar=False)
    _colocar_sobre_o_dino(passaro, dino)
    assert dino.rect.colliderect(passaro.rect)


def test_dino_abaixado_passa_por_baixo_do_passaro():
    dino, passaro = Dino(), Obstaculo(TIPO_PASSARO, ACAO_PULAR)
    dino.atualizar(abaixar=True)
    _colocar_sobre_o_dino(passaro, dino)
    assert not dino.rect.colliderect(passaro.rect)
