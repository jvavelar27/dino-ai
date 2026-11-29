"""Regras do jogo escritas como funções puras (sem Pygame), fáceis de testar."""
from src.config import (
    ACAO_ABAIXAR,
    ACAO_PULAR,
    AUMENTO_VELOCIDADE_POR_SEGUNDO,
    PIXELS_POR_PONTO,
    TAXA_ERRO_IA,
    TIPO_CACTO,
    VELOCIDADE_INICIAL,
    VELOCIDADE_MAXIMA,
)


def calcular_pontos(distancia):
    """Converte a distância percorrida (em pixels) em pontos inteiros."""
    return int(distancia // PIXELS_POR_PONTO)


def calcular_velocidade(tempo_segundos):
    """Velocidade do jogo: cresce com o tempo, mas nunca passa do máximo."""
    velocidade = VELOCIDADE_INICIAL + tempo_segundos * AUMENTO_VELOCIDADE_POR_SEGUNDO
    return min(velocidade, VELOCIDADE_MAXIMA)


def perder_vida(vidas):
    """Retira uma vida, sem deixar o total ficar negativo."""
    return max(0, vidas - 1)


def fim_de_jogo(vidas):
    """A partida termina quando as vidas acabam."""
    return vidas <= 0


def acao_correta(tipo_obstaculo):
    """Ação certa para cada obstáculo: pular o cacto, abaixar para o pássaro."""
    return ACAO_PULAR if tipo_obstaculo == TIPO_CACTO else ACAO_ABAIXAR


def ia_vai_errar(sorteio):
    """Decide se a IA erra, dado um número aleatório entre 0 e 1."""
    return sorteio < TAXA_ERRO_IA


def recomendar_acao(tipo_obstaculo, errar):
    """Recomendação da IA simulada: a ação correta, ou a oposta quando ela erra."""
    correta = acao_correta(tipo_obstaculo)
    if not errar:
        return correta
    # Quando erra, recomenda a ação contrária
    return ACAO_ABAIXAR if correta == ACAO_PULAR else ACAO_PULAR


def proximo_obstaculo(obstaculos, rect_dino):
    """Primeiro obstáculo que ainda não ficou para trás do dino (ou None)."""
    for obstaculo in obstaculos:
        # A lista está em ordem de criação: o primeiro à frente é o mais próximo
        if obstaculo.rect.right >= rect_dino.left:
            return obstaculo
    return None
