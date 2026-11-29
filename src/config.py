"""Constantes do jogo: tela, cores, física, dificuldade, IA e caminhos de arquivos.

QUANDO MEXER NESTE ARQUIVO
    Quase todo ajuste de "sensação" do jogo (mais rápido, mais fácil, mais vidas,
    IA mais ou menos confiável) é só trocar um número aqui. Nenhum outro arquivo
    precisa mudar. Cada constante diz o que acontece se você aumentar ou diminuir.

ETIQUETAS PARA BUSCA (Ctrl+F)
    [AJUSTE]  valor que você pode trocar livremente.
    [TEMA-IA] valor ligado ao tema "IA no cotidiano" (assistente que pode errar).
"""
from pathlib import Path

# =============================================================================
# CAMINHOS DE ARQUIVOS
# =============================================================================
# Path(__file__) é este arquivo; .parent.parent sobe duas pastas até a raiz do projeto.
# Assim o jogo acha o recorde mesmo se for executado de outra pasta.
RAIZ = Path(__file__).resolve().parent.parent
CAMINHO_RECORDE = RAIZ / "data" / "recorde.txt"    # onde o recorde fica salvo

# =============================================================================
# TELA
# =============================================================================
LARGURA_TELA = 800                  # [AJUSTE] largura da janela, em pixels
ALTURA_TELA = 400                   # [AJUSTE] altura da janela, em pixels
FPS = 60                            # [AJUSTE] quadros por segundo (maior = mais fluido)
TITULO_JOGO = "Dino AI - Confie ou Desvie"   # texto da barra da janela
Y_CHAO = 320                        # [AJUSTE] altura da linha do chão (0 = topo da tela)
ESPESSURA_LINHA_CHAO = 2            # [AJUSTE] espessura da linha do chão, em pixels

# Tamanhos das fontes (None = fonte padrão do Pygame, usada em src/jogo.py)
TAMANHO_FONTE = 28                  # [AJUSTE] textos normais (HUD, menu, fim de jogo)
TAMANHO_FONTE_GRANDE = 56           # [AJUSTE] títulos ("Dino AI", "Fim de jogo")

# Bolinhas de vida no canto superior direito da HUD
RAIO_BOLA_VIDA = 10                 # [AJUSTE] raio de cada bolinha, em pixels
ESPACO_ENTRE_VIDAS = 30             # [AJUSTE] espaçamento e margem direita das bolinhas
Y_BOLA_VIDA = 28                    # [AJUSTE] altura (eixo Y) das bolinhas na tela

# =============================================================================
# CORES (R, G, B, de 0 a 255)
# =============================================================================
COR_FUNDO = (247, 247, 247)         # fundo da tela
COR_TEXTO = (50, 50, 50)            # textos, linha do chão e olho do dino
COR_DINO = (60, 140, 70)            # corpo do dino
COR_CACTO = (30, 100, 50)           # cacto
COR_PASSARO = (110, 110, 130)       # pássaro
COR_IA = (40, 90, 200)              # mensagem do assistente de IA
COR_VIDA_CHEIA = (220, 40, 40)      # bolinha de vida restante (e o "Fim de jogo")
COR_VIDA_VAZIA = (200, 200, 200)    # bolinha de vida perdida

# =============================================================================
# DINO
# =============================================================================
VIDAS_INICIAIS = 3                  # [AJUSTE] vidas no começo da partida
DINO_X = 80                         # posição horizontal fixa (ele não anda para os lados)

# Tamanho em pé e abaixado. Esses números definem também a área de colisão.
DINO_LARGURA_EM_PE = 40
DINO_ALTURA_EM_PE = 60
DINO_LARGURA_ABAIXADO = 55
DINO_ALTURA_ABAIXADO = 30           # precisa ser menor que a altura livre sob o pássaro

# Física do pulo (altura do pulo ≈ FORCA_PULO² / (2 × GRAVIDADE) ≈ 140 pixels)
FORCA_PULO = -15.0                  # [AJUSTE] impulso inicial; mais negativo = pulo mais alto
GRAVIDADE = 0.8                     # [AJUSTE] queda por quadro; maior = pulo mais curto

# Animação das pernas: a cada quantos pixels percorridos elas alternam
PIXELS_POR_PASSO = 40               # [AJUSTE] menor = pernas se mexem mais rápido

# =============================================================================
# OBSTÁCULOS
# =============================================================================
TIPO_CACTO = "cacto"                # nomes usados em todo o código para identificar o tipo
TIPO_PASSARO = "passaro"
TIPOS_OBSTACULO = (TIPO_CACTO, TIPO_PASSARO)   # tipos que podem ser sorteados

# Chance relativa de cada tipo, na MESMA ordem de TIPOS_OBSTACULO.
# (1, 1) = 50% cacto e 50% pássaro; (1, 3) = 25% cacto e 75% pássaro.
PESOS_OBSTACULO = (1, 1)            # [AJUSTE] aumente um número para o tipo aparecer mais

# tipo: (largura, altura, elevação em relação ao chão), em pixels.
# Pássaro: elevação 35 + altura 25 = fica entre 35 e 60 pixels acima do chão.
# O dino em pé (60 de altura) bate nele; o dino abaixado (30 de altura) passa por baixo.
DIMENSOES_OBSTACULO = {
    TIPO_CACTO: (25, 50, 0),
    TIPO_PASSARO: (40, 25, 35),
}

# Espaçamento entre obstáculos, medido em pixels percorridos (não em tempo).
DISTANCIA_PRIMEIRO_OBSTACULO = 100   # [AJUSTE] quando aparece o 1º obstáculo
DISTANCIA_MIN_ENTRE_OBSTACULOS = 600  # [AJUSTE] menor = jogo mais difícil
DISTANCIA_MAX_ENTRE_OBSTACULOS = 900  # [AJUSTE] a distância é sorteada entre MIN e MAX

# =============================================================================
# DIFICULDADE E PONTUAÇÃO
# =============================================================================
VELOCIDADE_INICIAL = 6.0                 # [AJUSTE] pixels por quadro no começo
VELOCIDADE_MAXIMA = 13.0                 # [AJUSTE] teto da velocidade (acima disso fica injogável)
AUMENTO_VELOCIDADE_POR_SEGUNDO = 0.25    # [AJUSTE] quanto o jogo acelera a cada segundo
PIXELS_POR_PONTO = 10                    # [AJUSTE] a cada 10 pixels percorridos = 1 ponto
PONTOS_POR_OBSTACULO_DESVIADO = 0        # [AJUSTE] bônus por obstáculo que sai da tela
                                         # sem colidir (0 = pontuação só por distância)

# =============================================================================
# ASSISTENTE DE IA SIMULADA
# =============================================================================
ACAO_PULAR = "PULAR"                # textos que a IA mostra na tela
ACAO_ABAIXAR = "ABAIXAR"
TAXA_ERRO_IA = 0.3                  # [AJUSTE] [TEMA-IA] 0.3 = 30% das recomendações erradas
                                    # (0 = IA perfeita; 1 = IA sempre errada)
IA_ATIVA_INICIAL = True             # [AJUSTE] [TEMA-IA] True = assistente já ligado ao abrir
                                    # o jogo; False = jogador liga com a tecla A

# =============================================================================
# ESTADOS DO JOGO (qual tela está ativa)
# =============================================================================
ESTADO_MENU = "menu"                # tela inicial, antes de começar
ESTADO_JOGANDO = "jogando"          # partida em andamento
ESTADO_FIM = "fim"                  # tela de fim de jogo
