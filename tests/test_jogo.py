"""Testes da classe Jogo (src/jogo.py): estados, vidas, colisões e recorde.

Como funcionam:
    - O Pygame roda sem janela (configurado em conftest.py).
    - A fixture `jogo` entrega um Jogo novo, já em partida, gravando o recorde numa
      pasta temporária.
    - `tecla(...)` simula o aperto de uma tecla; `bater_em_cacto(jogo)` coloca um
      cacto em cima do dino e avança um quadro (custa 1 vida).
"""
import pygame
import pytest

from src.config import (
    ACAO_PULAR,
    ESTADO_FIM,
    ESTADO_JOGANDO,
    ESTADO_MENU,
    TIPO_CACTO,
    VIDAS_INICIAIS,
)
from src.dados import carregar_recorde
from src.entidades import Obstaculo
from src.jogo import Jogo


@pytest.fixture
def jogo(tmp_path):
    """Jogo novo, já em partida, gravando o recorde numa pasta temporária."""
    novo = Jogo(caminho_recorde=tmp_path / "recorde.txt")
    novo.iniciar_partida()
    novo.distancia_proximo_obstaculo = 10**9      # evita obstáculos aleatórios nos testes
    yield novo
    pygame.quit()


def tecla(codigo):
    """Cria um evento de tecla pressionada."""
    return pygame.event.Event(pygame.KEYDOWN, key=codigo)


def bater_em_cacto(jogo):
    """Coloca um cacto em cima do dino e avança um quadro."""
    cacto = Obstaculo(TIPO_CACTO, ACAO_PULAR)
    cacto.x = jogo.dino.rect.left + 5
    jogo.obstaculos = [cacto]
    jogo.atualizar(abaixar=False)


def test_dino_comeca_com_tres_vidas(jogo):
    assert VIDAS_INICIAIS == 3
    assert jogo.vidas == 3


def test_jogo_novo_comeca_no_menu(tmp_path):
    novo = Jogo(caminho_recorde=tmp_path / "recorde.txt")
    assert novo.estado == ESTADO_MENU
    pygame.quit()


def test_enter_inicia_a_partida(tmp_path):
    novo = Jogo(caminho_recorde=tmp_path / "recorde.txt")
    novo.tratar_evento(tecla(pygame.K_RETURN))
    assert novo.estado == ESTADO_JOGANDO
    pygame.quit()


def test_colisao_tira_uma_vida_e_remove_o_obstaculo(jogo):
    bater_em_cacto(jogo)
    assert jogo.vidas == 2
    assert jogo.obstaculos == []
    assert jogo.estado == ESTADO_JOGANDO


def test_tres_colisoes_terminam_o_jogo(jogo):
    for _ in range(3):
        bater_em_cacto(jogo)
    assert jogo.vidas == 0
    assert jogo.estado == ESTADO_FIM


def test_jogo_nao_atualiza_depois_do_fim(jogo):
    for _ in range(3):
        bater_em_cacto(jogo)
    pontos = jogo.pontos
    jogo.atualizar(abaixar=False)
    assert jogo.pontos == pontos


def test_pontos_aumentam_enquanto_joga(jogo):
    for _ in range(60):
        jogo.atualizar(abaixar=False)
    assert jogo.pontos > 0


def test_espaco_faz_o_dino_pular(jogo):
    jogo.tratar_evento(tecla(pygame.K_SPACE))
    jogo.atualizar(abaixar=False)
    assert not jogo.dino.no_chao()


def test_seta_para_cima_tambem_faz_o_dino_pular(jogo):
    jogo.tratar_evento(tecla(pygame.K_UP))
    jogo.atualizar(abaixar=False)
    assert not jogo.dino.no_chao()


def test_tecla_a_liga_e_desliga_a_ia(jogo):
    assert jogo.ia_ativa
    jogo.tratar_evento(tecla(pygame.K_a))
    assert not jogo.ia_ativa
    jogo.tratar_evento(tecla(pygame.K_a))
    assert jogo.ia_ativa


def test_esc_encerra_o_jogo(jogo):
    jogo.tratar_evento(tecla(pygame.K_ESCAPE))
    assert not jogo.rodando


def test_enter_reinicia_depois_do_fim(jogo):
    for _ in range(3):
        bater_em_cacto(jogo)
    jogo.tratar_evento(tecla(pygame.K_RETURN))
    assert jogo.estado == ESTADO_JOGANDO
    assert jogo.vidas == VIDAS_INICIAIS


def test_novo_recorde_e_salvo_em_disco(jogo):
    jogo.distancia = 5000                         # simula uma corrida longa
    for _ in range(3):
        bater_em_cacto(jogo)
    assert jogo.novo_recorde
    assert carregar_recorde(jogo.caminho_recorde) == jogo.recorde > 0


def test_recorde_nao_diminui(jogo):
    jogo.recorde = 10**6
    for _ in range(3):
        bater_em_cacto(jogo)
    assert not jogo.novo_recorde
    assert jogo.recorde == 10**6


def test_desenhar_nao_gera_erro_em_nenhum_estado(jogo):
    jogo.estado = ESTADO_MENU
    jogo.desenhar()
    jogo.estado = ESTADO_JOGANDO
    jogo.desenhar()
    jogo.estado = ESTADO_FIM
    jogo.desenhar()
