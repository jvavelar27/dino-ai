"""Regras do jogo escritas como funções puras (sem Pygame, sem tela, sem teclado).

QUANDO MEXER NESTE ARQUIVO
    Para mudar COMO se calcula algo: a pontuação, a velocidade, a perda de vidas ou
    a recomendação da IA. Por serem funções puras (mesma entrada = mesma saída),
    elas são fáceis de testar: veja `tests/test_logica.py`.

ONDE CADA FUNÇÃO É USADA
    calcular_pontos      -> Jogo.atualizar        (src/jogo.py)
    calcular_velocidade  -> Jogo.atualizar
    perder_vida          -> Jogo._mover_obstaculos
    fim_de_jogo          -> Jogo.atualizar
    acao_correta         -> recomendar_acao (abaixo)
    ia_vai_errar         -> Jogo._criar_obstaculo
    recomendar_acao      -> Jogo._criar_obstaculo
    proximo_obstaculo    -> Jogo._desenhar_hud

ETIQUETAS PARA BUSCA (Ctrl+F)
    [REGRA]   regra do jogo.
    [TEMA-IA] parte do assistente de IA simulada.
"""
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


# =============================================================================
# PONTUAÇÃO E DIFICULDADE
# =============================================================================

def calcular_pontos(distancia):
    """[REGRA] Converte a distância percorrida (em pixels) em pontos inteiros.

    Exemplo: calcular_pontos(1000) devolve 100 (com 10 pixels por ponto).
    Para ganhar pontos mais rápido ou mais devagar, mude PIXELS_POR_PONTO em config.py.
    """
    # `//` é a divisão inteira: descarta a fração (19 pixels ainda dão 1 ponto, não 1,9)
    return int(distancia // PIXELS_POR_PONTO)


def calcular_velocidade(tempo_segundos):
    """[REGRA] Velocidade do jogo: sobe com o tempo, mas nunca passa do máximo.

    Exemplo: aos 0 s devolve 6.0; aos 10 s devolve 8.5; depois de ~28 s fica em 13.0.
    """
    # Velocidade = inicial + (segundos jogados × aceleração por segundo)
    velocidade = VELOCIDADE_INICIAL + tempo_segundos * AUMENTO_VELOCIDADE_POR_SEGUNDO
    # min() garante o teto: se passou de VELOCIDADE_MAXIMA, devolve o máximo
    return min(velocidade, VELOCIDADE_MAXIMA)


# =============================================================================
# VIDAS
# =============================================================================

def perder_vida(vidas):
    """[REGRA] Retira uma vida, sem deixar o total ficar negativo.

    Exemplo: perder_vida(3) devolve 2; perder_vida(0) devolve 0.
    """
    # max(0, ...) impede o número de vidas de ficar abaixo de zero
    return max(0, vidas - 1)


def fim_de_jogo(vidas):
    """[REGRA] A partida termina quando as vidas acabam (0 ou menos)."""
    return vidas <= 0


# =============================================================================
# ASSISTENTE DE IA SIMULADA
# =============================================================================

def acao_correta(tipo_obstaculo):
    """[REGRA] Ação certa para cada obstáculo: pular o cacto, abaixar para o pássaro."""
    return ACAO_PULAR if tipo_obstaculo == TIPO_CACTO else ACAO_ABAIXAR


def ia_vai_errar(sorteio):
    """[TEMA-IA] Decide se a IA erra, a partir de um número aleatório entre 0 e 1.

    Com TAXA_ERRO_IA = 0.3, sorteios abaixo de 0.3 (30% dos casos) viram erro.
    O número é recebido como parâmetro (em vez de sorteado aqui dentro) para que os
    testes possam escolher o sorteio e conferir os dois resultados.
    """
    return sorteio < TAXA_ERRO_IA


def recomendar_acao(tipo_obstaculo, errar):
    """[TEMA-IA] Recomendação da IA: a ação correta, ou a oposta quando ela erra.

    Parâmetros:
        tipo_obstaculo: TIPO_CACTO ou TIPO_PASSARO.
        errar: True se a IA deve errar nesta recomendação.
    """
    correta = acao_correta(tipo_obstaculo)
    if not errar:
        return correta
    # Quando erra, recomenda a ação contrária (ex.: manda pular diante de um pássaro)
    return ACAO_ABAIXAR if correta == ACAO_PULAR else ACAO_PULAR


def proximo_obstaculo(obstaculos, rect_dino):
    """Devolve o primeiro obstáculo que ainda não ficou para trás do dino (ou None).

    É o obstáculo sobre o qual a IA dá a recomendação exibida na tela.
    """
    for obstaculo in obstaculos:
        # A lista está em ordem de criação, então o primeiro que ainda está à frente
        # do dino (borda direita >= borda esquerda do dino) é o mais próximo.
        if obstaculo.rect.right >= rect_dino.left:
            return obstaculo
    return None   # nenhum obstáculo à frente
