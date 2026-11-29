"""Classe principal do jogo: estado, loop, regras e desenho da tela."""
import random

import pygame

from src.config import (
    ALTURA_TELA,
    CAMINHO_RECORDE,
    COR_CACTO,
    COR_DINO,
    COR_FUNDO,
    COR_IA,
    COR_PASSARO,
    COR_TEXTO,
    COR_VIDA_CHEIA,
    COR_VIDA_VAZIA,
    DISTANCIA_MAX_ENTRE_OBSTACULOS,
    DISTANCIA_MIN_ENTRE_OBSTACULOS,
    DISTANCIA_PRIMEIRO_OBSTACULO,
    ESTADO_FIM,
    ESTADO_JOGANDO,
    ESTADO_MENU,
    FPS,
    LARGURA_TELA,
    TIPO_CACTO,
    TIPOS_OBSTACULO,
    TITULO_JOGO,
    VELOCIDADE_INICIAL,
    VIDAS_INICIAIS,
    Y_CHAO,
)
from src.dados import carregar_recorde, salvar_recorde
from src.entidades import Dino, Obstaculo
from src.logica import (
    calcular_pontos,
    calcular_velocidade,
    fim_de_jogo,
    ia_vai_errar,
    perder_vida,
    proximo_obstaculo,
    recomendar_acao,
)


class Jogo:
    """Controla a janela, o estado da partida e o ciclo eventos -> atualizar -> desenhar."""

    def __init__(self, caminho_recorde=CAMINHO_RECORDE):
        pygame.init()
        self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
        pygame.display.set_caption(TITULO_JOGO)
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.Font(None, 28)           # fonte padrão do Pygame
        self.fonte_grande = pygame.font.Font(None, 56)

        self.caminho_recorde = caminho_recorde
        self.recorde = carregar_recorde(caminho_recorde)  # recorde salvo em disco
        self.ia_ativa = True                              # assistente de IA ligado
        self.rodando = True                               # False encerra o programa
        self._resetar_partida()
        self.estado = ESTADO_MENU                         # começa no menu

    # ------------------------------------------------------------------ estado

    def _resetar_partida(self):
        """Zera tudo o que pertence a uma partida."""
        self.dino = Dino()
        self.obstaculos = []                              # obstáculos na tela, em ordem de criação
        self.vidas = VIDAS_INICIAIS
        self.pontos = 0
        self.distancia = 0.0                              # pixels percorridos
        self.tempo = 0.0                                  # segundos de partida
        self.velocidade = VELOCIDADE_INICIAL
        self.distancia_proximo_obstaculo = DISTANCIA_PRIMEIRO_OBSTACULO
        self.novo_recorde = False

    def iniciar_partida(self):
        """Começa (ou reinicia) uma partida."""
        self._resetar_partida()
        self.estado = ESTADO_JOGANDO

    def alternar_ia(self):
        """Liga ou desliga o assistente de IA."""
        self.ia_ativa = not self.ia_ativa

    def _terminar_partida(self):
        """Encerra a partida e salva o recorde, se foi batido."""
        self.estado = ESTADO_FIM
        if self.pontos > self.recorde:
            self.recorde = self.pontos
            self.novo_recorde = True
            salvar_recorde(self.caminho_recorde, self.recorde)

    # ----------------------------------------------------------------- eventos

    def tratar_evento(self, evento):
        """Reage a um único evento (fechar janela ou tecla pressionada)."""
        if evento.type == pygame.QUIT:
            self.rodando = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                self.rodando = False
            elif evento.key == pygame.K_a:
                self.alternar_ia()
            elif evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                if self.estado != ESTADO_JOGANDO:         # Enter só vale no menu e no fim
                    self.iniciar_partida()
            elif evento.key in (pygame.K_SPACE, pygame.K_UP):   # espaço ou seta para cima
                if self.estado == ESTADO_JOGANDO:
                    self.dino.pular()

    # --------------------------------------------------------------- atualizar

    def _criar_obstaculo(self):
        """Cria um obstáculo aleatório já com a recomendação (certa ou errada) da IA."""
        tipo = random.choice(TIPOS_OBSTACULO)
        errar = ia_vai_errar(random.random())
        return Obstaculo(tipo, recomendar_acao(tipo, errar))

    def _gerar_obstaculos(self):
        """Cria um novo obstáculo quando o dino percorre a distância planejada."""
        if self.distancia >= self.distancia_proximo_obstaculo:
            self.obstaculos.append(self._criar_obstaculo())
            self.distancia_proximo_obstaculo += random.randint(
                DISTANCIA_MIN_ENTRE_OBSTACULOS, DISTANCIA_MAX_ENTRE_OBSTACULOS
            )

    def _mover_obstaculos(self):
        """Move os obstáculos, tira vidas nas colisões e descarta os que saíram."""
        for obstaculo in list(self.obstaculos):           # cópia: vamos remover durante o loop
            obstaculo.atualizar(self.velocidade)
            if self.dino.rect.colliderect(obstaculo.rect):
                self.vidas = perder_vida(self.vidas)      # cada colisão custa uma vida
                self.obstaculos.remove(obstaculo)         # o obstáculo some ao bater
            elif obstaculo.saiu_da_tela():
                self.obstaculos.remove(obstaculo)

    def atualizar(self, abaixar):
        """Avança a simulação em um quadro (só quando a partida está em andamento)."""
        if self.estado != ESTADO_JOGANDO:
            return
        self.dino.atualizar(abaixar)
        self.tempo += 1 / FPS                             # cada quadro dura 1/FPS segundo
        self.velocidade = calcular_velocidade(self.tempo)
        self.distancia += self.velocidade
        self.pontos = calcular_pontos(self.distancia)
        self._gerar_obstaculos()
        self._mover_obstaculos()
        if fim_de_jogo(self.vidas):
            self._terminar_partida()

    # ------------------------------------------------------------------ desenho

    def _texto(self, texto, fonte, cor, **posicao):
        """Desenha um texto; `posicao` é um argumento do Rect (ex.: center=(x, y))."""
        imagem = fonte.render(texto, True, cor)
        self.tela.blit(imagem, imagem.get_rect(**posicao))

    def _desenhar_cena(self):
        """Desenha chão, obstáculos e dino."""
        pygame.draw.line(self.tela, COR_TEXTO, (0, Y_CHAO), (LARGURA_TELA, Y_CHAO), 2)
        for obstaculo in self.obstaculos:
            cor = COR_CACTO if obstaculo.tipo == TIPO_CACTO else COR_PASSARO
            pygame.draw.rect(self.tela, cor, obstaculo.rect)
        self._desenhar_dino()

    def _desenhar_dino(self):
        """Desenha o dinossauro com formas simples, dentro do retângulo de colisão."""
        x, y = self.dino.rect.topleft
        # Alterna as pernas a cada 40 pixels percorridos (só dá passos no chão)
        passo = self.dino.no_chao() and int(self.distancia // 40) % 2 == 0

        def forma(retangulo):
            """Desenha um retângulo (x, y, largura, altura) relativo ao canto do dino."""
            pygame.draw.rect(self.tela, COR_DINO, (x + retangulo[0], y + retangulo[1],
                                                   retangulo[2], retangulo[3]))

        if self.dino.abaixado:
            pygame.draw.polygon(self.tela, COR_DINO,                   # cauda
                                [(x + 10, y + 9), (x, y + 14), (x + 10, y + 20)])
            forma((8, 8, 32, 14))                                      # corpo deitado
            forma((36, 4, 19, 14))                                     # cabeça
            forma((14, 22, 7, 8 if passo else 5))                      # perna de trás
            forma((28, 22, 7, 5 if passo else 8))                      # perna da frente
            olho = (x + 47, y + 7, 4, 4)
        else:
            pygame.draw.polygon(self.tela, COR_DINO,                   # cauda
                                [(x + 6, y + 26), (x, y + 40), (x + 6, y + 46)])
            forma((4, 24, 28, 24))                                     # corpo
            forma((14, 14, 14, 14))                                    # pescoço
            forma((16, 0, 24, 18))                                     # cabeça com focinho
            forma((26, 32, 8, 4))                                      # bracinho
            forma((8, 48, 8, 12 if passo else 8))                      # perna de trás
            forma((20, 48, 8, 8 if passo else 12))                     # perna da frente
            olho = (x + 31, y + 4, 4, 4)
        pygame.draw.rect(self.tela, COR_TEXTO, olho)                   # olho

    def _desenhar_hud(self):
        """Desenha pontos, recorde, vidas e a recomendação da IA."""
        self._texto(f"Pontos: {self.pontos}", self.fonte, COR_TEXTO, topleft=(20, 15))
        self._texto(f"Recorde: {self.recorde}", self.fonte, COR_TEXTO, topleft=(20, 42))
        # Um círculo por vida: vermelho = restante, cinza = perdida
        for i in range(VIDAS_INICIAIS):
            cor = COR_VIDA_CHEIA if i < self.vidas else COR_VIDA_VAZIA
            pygame.draw.circle(self.tela, cor, (LARGURA_TELA - 30 - i * 30, 28), 10)
        # Mensagem da IA
        if self.ia_ativa:
            alvo = proximo_obstaculo(self.obstaculos, self.dino.rect)
            mensagem = f"IA recomenda: {alvo.recomendacao}" if alvo else "IA: sem obstáculos"
        else:
            mensagem = "IA desligada (A para ligar)"
        self._texto(mensagem, self.fonte, COR_IA, center=(LARGURA_TELA // 2, 28))

    def _desenhar_menu(self):
        """Tela inicial com título e controles."""
        self._texto("Dino AI - Confie ou Desvie", self.fonte_grande, COR_TEXTO,
                    center=(LARGURA_TELA // 2, 110))
        linhas = [
            "Espaço ou Seta para cima: pular",
            "Seta para baixo: abaixar",
            "A: ligar/desligar a IA (ela pode errar!)",
            "Enter: iniciar      ESC: sair",
        ]
        for i, linha in enumerate(linhas):
            self._texto(linha, self.fonte, COR_TEXTO, center=(LARGURA_TELA // 2, 170 + i * 30))

    def _desenhar_fim(self):
        """Tela de fim de jogo."""
        self._texto("Fim de jogo", self.fonte_grande, COR_VIDA_CHEIA,
                    center=(LARGURA_TELA // 2, 120))
        self._texto(f"Pontos: {self.pontos}", self.fonte, COR_TEXTO,
                    center=(LARGURA_TELA // 2, 170))
        if self.novo_recorde:
            self._texto("Novo recorde!", self.fonte, COR_IA, center=(LARGURA_TELA // 2, 200))
        self._texto("Enter: jogar de novo", self.fonte, COR_TEXTO,
                    center=(LARGURA_TELA // 2, 240))

    def desenhar(self):
        """Desenha o quadro completo conforme o estado atual."""
        self.tela.fill(COR_FUNDO)
        self._desenhar_cena()
        self._desenhar_hud()
        if self.estado == ESTADO_MENU:
            self._desenhar_menu()
        elif self.estado == ESTADO_FIM:
            self._desenhar_fim()
        pygame.display.flip()                             # mostra o quadro pronto

    # -------------------------------------------------------------------- loop

    def executar(self):
        """Loop principal: eventos -> atualizar -> desenhar, até o jogador sair."""
        while self.rodando:
            self.relogio.tick(FPS)                        # limita a FPS quadros por segundo
            for evento in pygame.event.get():
                self.tratar_evento(evento)
            self.atualizar(pygame.key.get_pressed()[pygame.K_DOWN])
            self.desenhar()
        pygame.quit()
