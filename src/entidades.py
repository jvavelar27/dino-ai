"""Entidades do jogo: o Dino (jogador) e os Obstáculos (cacto e pássaro).

QUANDO MEXER NESTE ARQUIVO
    Para mudar o comportamento físico dos personagens: como o dino pula e se abaixa,
    onde ficam os obstáculos e como eles se movem. Tamanhos, gravidade e força do
    pulo ficam em config.py. O DESENHO dos personagens fica em src/jogo.py.

IDEIA CENTRAL
    Cada entidade guarda um `rect` (pygame.Rect: x, y, largura, altura). Ele é a
    "caixa de colisão": o jogo detecta batidas comparando os rects com `colliderect`.

ETIQUETAS PARA BUSCA (Ctrl+F)
    [REGRA]  regra física ou de colisão.
"""
import pygame

from src.config import (
    DIMENSOES_OBSTACULO,
    DINO_ALTURA_ABAIXADO,
    DINO_ALTURA_EM_PE,
    DINO_LARGURA_ABAIXADO,
    DINO_LARGURA_EM_PE,
    DINO_X,
    FORCA_PULO,
    GRAVIDADE,
    LARGURA_TELA,
    Y_CHAO,
)


class Dino:
    """O dinossauro: fica parado no eixo X (o cenário é que anda), pula e se abaixa."""

    def __init__(self):
        # Posição vertical dos "pés". Usamos float para a física ficar suave
        # (o rect só aceita números inteiros).
        self.base_y = float(Y_CHAO)
        self.vel_y = 0.0                   # velocidade vertical (negativo = subindo)
        self.abaixado = False              # True enquanto está agachado
        self.rect = pygame.Rect(0, 0, DINO_LARGURA_EM_PE, DINO_ALTURA_EM_PE)
        self._atualizar_rect()             # posiciona o rect no chão

    def no_chao(self):
        """True quando os pés do dino tocam o chão."""
        return self.base_y >= Y_CHAO

    def pular(self):
        """[REGRA] Inicia um pulo, mas só se estiver no chão (não existe pulo duplo)."""
        if self.no_chao():
            self.vel_y = FORCA_PULO        # impulso para cima (valor negativo)

    def atualizar(self, abaixar):
        """Avança um quadro: aplica gravidade, move o dino e decide se está abaixado.

        Parâmetro `abaixar`: True se a seta para baixo está pressionada.
        """
        self.vel_y += GRAVIDADE            # a gravidade aumenta a velocidade para baixo
        self.base_y += self.vel_y          # move o dino na vertical
        if self.base_y >= Y_CHAO:          # chegou ao chão: para de cair
            self.base_y = float(Y_CHAO)
            self.vel_y = 0.0
        # [REGRA] só dá para abaixar com os pés no chão (não agacha no ar)
        self.abaixado = abaixar and self.no_chao()
        self._atualizar_rect()

    def _atualizar_rect(self):
        """Ajusta a caixa de colisão ao tamanho (em pé/abaixado) e à posição atuais."""
        if self.abaixado:
            self.rect.size = (DINO_LARGURA_ABAIXADO, DINO_ALTURA_ABAIXADO)
        else:
            self.rect.size = (DINO_LARGURA_EM_PE, DINO_ALTURA_EM_PE)
        # Ancora pelos pés (canto inferior esquerdo): ao abaixar, o topo desce
        # e os pés continuam no chão.
        self.rect.bottomleft = (DINO_X, round(self.base_y))


class Obstaculo:
    """Um cacto (no chão) ou um pássaro (no ar) que se move para a esquerda."""

    def __init__(self, tipo, recomendacao):
        self.tipo = tipo                   # TIPO_CACTO ou TIPO_PASSARO
        self.recomendacao = recomendacao   # o que a IA recomenda para este obstáculo
        # Tamanho e altura do voo vêm de DIMENSOES_OBSTACULO (config.py)
        largura, altura, elevacao = DIMENSOES_OBSTACULO[tipo]
        self.x = float(LARGURA_TELA)       # nasce na borda direita da tela (float = suave)
        self.rect = pygame.Rect(LARGURA_TELA, 0, largura, altura)
        # Apoia no chão; se houver elevação (pássaro), fica no ar
        self.rect.bottom = Y_CHAO - elevacao

    def atualizar(self, velocidade):
        """Move o obstáculo para a esquerda, na velocidade atual do jogo."""
        self.x -= velocidade
        self.rect.x = round(self.x)        # o rect usa o valor arredondado

    def saiu_da_tela(self):
        """True quando já passou totalmente pela borda esquerda (pode ser descartado)."""
        return self.rect.right < 0
