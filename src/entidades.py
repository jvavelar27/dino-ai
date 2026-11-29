"""Entidades do jogo: o Dino (jogador) e os Obstáculos."""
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
    """O dinossauro: corre parado no eixo X, pula e se abaixa."""

    def __init__(self):
        self.base_y = float(Y_CHAO)          # posição dos "pés" (float para a física ficar suave)
        self.vel_y = 0.0                     # velocidade vertical atual
        self.abaixado = False                # True enquanto está agachado
        self.rect = pygame.Rect(0, 0, DINO_LARGURA_EM_PE, DINO_ALTURA_EM_PE)
        self._atualizar_rect()

    def no_chao(self):
        """True quando os pés do dino tocam o chão."""
        return self.base_y >= Y_CHAO

    def pular(self):
        """Inicia um pulo, mas só se estiver no chão (sem pulo duplo)."""
        if self.no_chao():
            self.vel_y = FORCA_PULO

    def atualizar(self, abaixar):
        """Avança um quadro: aplica gravidade e define se está abaixado."""
        self.vel_y += GRAVIDADE              # a gravidade puxa o dino para baixo
        self.base_y += self.vel_y            # move o dino na vertical
        if self.base_y >= Y_CHAO:            # chegou ao chão: para de cair
            self.base_y = float(Y_CHAO)
            self.vel_y = 0.0
        self.abaixado = abaixar and self.no_chao()   # só abaixa se estiver no chão
        self._atualizar_rect()

    def _atualizar_rect(self):
        """Ajusta o retângulo de colisão ao tamanho e à posição atuais."""
        if self.abaixado:
            self.rect.size = (DINO_LARGURA_ABAIXADO, DINO_ALTURA_ABAIXADO)
        else:
            self.rect.size = (DINO_LARGURA_EM_PE, DINO_ALTURA_EM_PE)
        self.rect.bottomleft = (DINO_X, round(self.base_y))   # ancora pelos pés


class Obstaculo:
    """Um cacto (no chão) ou um pássaro (no ar) que se move para a esquerda."""

    def __init__(self, tipo, recomendacao):
        self.tipo = tipo                     # "cacto" ou "passaro"
        self.recomendacao = recomendacao     # o que a IA recomenda para este obstáculo
        largura, altura, elevacao = DIMENSOES_OBSTACULO[tipo]
        self.x = float(LARGURA_TELA)         # nasce na borda direita da tela
        self.rect = pygame.Rect(LARGURA_TELA, 0, largura, altura)
        self.rect.bottom = Y_CHAO - elevacao  # apoia no chão (ou voa, se houver elevação)

    def atualizar(self, velocidade):
        """Move o obstáculo para a esquerda na velocidade do jogo."""
        self.x -= velocidade
        self.rect.x = round(self.x)

    def saiu_da_tela(self):
        """True quando já passou totalmente pela borda esquerda."""
        return self.rect.right < 0
