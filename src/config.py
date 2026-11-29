"""Constantes do jogo: tela, física, dificuldade, cores e caminhos de arquivos."""
from pathlib import Path

# --- Caminhos ---------------------------------------------------------------
RAIZ = Path(__file__).resolve().parent.parent      # pasta raiz do projeto
CAMINHO_RECORDE = RAIZ / "data" / "recorde.txt"    # arquivo onde o recorde é salvo

# --- Tela -------------------------------------------------------------------
LARGURA_TELA = 800
ALTURA_TELA = 400
FPS = 60                                           # quadros por segundo
TITULO_JOGO = "Dino AI - Confie ou Desvie"
Y_CHAO = 320                                       # coordenada Y da linha do chão

# --- Cores (R, G, B) --------------------------------------------------------
COR_FUNDO = (247, 247, 247)
COR_TEXTO = (50, 50, 50)
COR_DINO = (60, 140, 70)
COR_CACTO = (30, 100, 50)
COR_PASSARO = (110, 110, 130)
COR_IA = (40, 90, 200)
COR_VIDA_CHEIA = (220, 40, 40)
COR_VIDA_VAZIA = (200, 200, 200)

# --- Dino -------------------------------------------------------------------
VIDAS_INICIAIS = 3                                 # o dino começa com 3 vidas
DINO_X = 80                                        # posição horizontal fixa
DINO_LARGURA_EM_PE = 40
DINO_ALTURA_EM_PE = 60
DINO_LARGURA_ABAIXADO = 55
DINO_ALTURA_ABAIXADO = 30
FORCA_PULO = -15.0                                 # velocidade vertical inicial do pulo
GRAVIDADE = 0.8                                    # aceleração para baixo, por quadro

# --- Obstáculos -------------------------------------------------------------
TIPO_CACTO = "cacto"
TIPO_PASSARO = "passaro"
TIPOS_OBSTACULO = (TIPO_CACTO, TIPO_PASSARO)
# tipo: (largura, altura, elevação em relação ao chão)
DIMENSOES_OBSTACULO = {
    TIPO_CACTO: (25, 50, 0),
    TIPO_PASSARO: (40, 25, 35),   # voa alto o bastante para o dino abaixado passar por baixo
}
DISTANCIA_PRIMEIRO_OBSTACULO = 100                 # pixels percorridos até o 1º obstáculo
DISTANCIA_MIN_ENTRE_OBSTACULOS = 600               # espaçamento mínimo (pixels)
DISTANCIA_MAX_ENTRE_OBSTACULOS = 900               # espaçamento máximo (pixels)

# --- Dificuldade e pontuação ------------------------------------------------
VELOCIDADE_INICIAL = 6.0                           # pixels por quadro
VELOCIDADE_MAXIMA = 13.0
AUMENTO_VELOCIDADE_POR_SEGUNDO = 0.25
PIXELS_POR_PONTO = 10                              # a cada 10 pixels percorridos = 1 ponto

# --- Assistente de IA simulada ----------------------------------------------
ACAO_PULAR = "PULAR"
ACAO_ABAIXAR = "ABAIXAR"
TAXA_ERRO_IA = 0.3                                 # 30% das recomendações são erradas

# --- Estados do jogo --------------------------------------------------------
ESTADO_MENU = "menu"
ESTADO_JOGANDO = "jogando"
ESTADO_FIM = "fim"
