"""Testes das regras puras do jogo (src/funcoes.py).

Estes testes não abrem janela nem usam teclado: só chamam funções e conferem o
resultado. Para adicionar um teste, copie um existente, dê um nome começando
com `test_` e use `assert` para dizer o que deve acontecer.

Seções do arquivo: pontuação, velocidade, vidas, assistente de IA, próximo obstáculo.
"""
import pygame

from src.config import (
    ACAO_ABAIXAR,
    ACAO_PULAR,
    TAXA_ERRO_IA,
    TIPO_CACTO,
    TIPO_PASSARO,
    VELOCIDADE_INICIAL,
    VELOCIDADE_MAXIMA,
)
from src.funcoes import (
    acao_correta,
    calcular_pontos,
    calcular_velocidade,
    fim_de_jogo,
    ia_vai_errar,
    perder_vida,
    proximo_obstaculo,
    recomendar_acao,
)


class ObstaculoFalso:
    """Substituto simples de Obstaculo: basta ter um `rect`."""

    def __init__(self, x):
        self.rect = pygame.Rect(x, 0, 20, 20)


# --- pontuação ---------------------------------------------------------------

def test_pontos_comecam_em_zero():
    assert calcular_pontos(0) == 0


def test_pontos_crescem_com_a_distancia():
    assert calcular_pontos(1000) == 100


def test_pontos_ignoram_fracao_de_ponto():
    assert calcular_pontos(19) == 1


# --- velocidade --------------------------------------------------------------

def test_velocidade_inicial_no_tempo_zero():
    assert calcular_velocidade(0) == VELOCIDADE_INICIAL


def test_velocidade_aumenta_com_o_tempo():
    assert calcular_velocidade(10) > calcular_velocidade(0)


def test_velocidade_tem_limite_maximo():
    assert calcular_velocidade(10_000) == VELOCIDADE_MAXIMA


# --- vidas -------------------------------------------------------------------

def test_perder_vida_reduz_em_um():
    assert perder_vida(3) == 2


def test_vidas_nunca_ficam_negativas():
    assert perder_vida(0) == 0


def test_fim_de_jogo_com_zero_vidas():
    assert fim_de_jogo(0) is True


def test_jogo_continua_com_vidas():
    assert fim_de_jogo(1) is False


# --- assistente de IA --------------------------------------------------------

def test_acao_correta_para_cacto_e_pular():
    assert acao_correta(TIPO_CACTO) == ACAO_PULAR


def test_acao_correta_para_passaro_e_abaixar():
    assert acao_correta(TIPO_PASSARO) == ACAO_ABAIXAR


def test_ia_sem_erro_recomenda_a_acao_correta():
    assert recomendar_acao(TIPO_CACTO, errar=False) == ACAO_PULAR
    assert recomendar_acao(TIPO_PASSARO, errar=False) == ACAO_ABAIXAR


def test_ia_com_erro_recomenda_a_acao_errada():
    assert recomendar_acao(TIPO_CACTO, errar=True) == ACAO_ABAIXAR
    assert recomendar_acao(TIPO_PASSARO, errar=True) == ACAO_PULAR


def test_ia_erra_quando_sorteio_e_baixo():
    assert ia_vai_errar(0.0) is True


def test_ia_acerta_quando_sorteio_e_alto():
    assert ia_vai_errar(TAXA_ERRO_IA) is False   # o limite exato já conta como acerto
    assert ia_vai_errar(0.99) is False


# --- próximo obstáculo -------------------------------------------------------

def test_proximo_obstaculo_ignora_os_que_ficaram_para_tras():
    dino = pygame.Rect(80, 260, 40, 60)
    atras = ObstaculoFalso(x=10)        # termina em x=30, antes do dino (x=80)
    na_frente = ObstaculoFalso(x=300)
    assert proximo_obstaculo([atras, na_frente], dino) is na_frente


def test_proximo_obstaculo_sem_obstaculos_devolve_none():
    assert proximo_obstaculo([], pygame.Rect(80, 260, 40, 60)) is None
