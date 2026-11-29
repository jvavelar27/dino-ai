"""Classe principal do jogo: estado da partida, teclas, loop e desenho da tela.

COMO O JOGO FUNCIONA (a cada quadro, 60 vezes por segundo)
    1. tratar_evento()  -> lê teclas e cliques (pular, ligar IA, sair...)
    2. atualizar()      -> move dino e obstáculos, detecta colisões, conta pontos
    3. desenhar()       -> pinta tudo na tela
    O método executar() repete esses 3 passos até o jogador sair.

MAPA DO ARQUIVO (use Ctrl+F no nome do método)
    __init__ ................ cria a janela e o estado inicial
    _resetar_partida ........ zera vidas, pontos, obstáculos (início de cada partida)
    iniciar_partida ......... começa/reinicia a partida
    alternar_ia ............. liga/desliga o assistente de IA
    _terminar_partida ....... fim de jogo + salvar recorde
    tratar_evento ........... [TECLA] teclas do jogo
    _criar_obstaculo ........ sorteia obstáculo e a recomendação da IA
    _gerar_obstaculos ....... decide QUANDO nasce um novo obstáculo
    _mover_obstaculos ....... move obstáculos e trata colisões (perda de vida)
    atualizar ............... [REGRA] um quadro da simulação
    _texto .................. auxiliar: escreve um texto na tela
    _desenhar_cena .......... [TELA] chão, obstáculos e dino
    _desenhar_dino .......... [TELA] formas que compõem o dinossauro
    _desenhar_hud ........... [TELA] pontos, recorde, vidas e mensagem da IA
    _desenhar_menu .......... [TELA] tela inicial
    _desenhar_fim ........... [TELA] tela de fim de jogo
    desenhar ................ escolhe o que desenhar conforme o estado
    executar ................ loop principal

ETIQUETAS PARA BUSCA (Ctrl+F)
    [TECLA]   controles do teclado.
    [REGRA]   regra do jogo.
    [TELA]    desenho e textos na tela.
    [TEMA-IA] parte do assistente de IA simulada.
    [ARQUIVO] gravação do recorde.
"""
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
    ESPESSURA_LINHA_CHAO,
    ESPACO_ENTRE_VIDAS,
    ESTADO_FIM,
    ESTADO_JOGANDO,
    ESTADO_MENU,
    FPS,
    IA_ATIVA_INICIAL,
    LARGURA_TELA,
    PESOS_OBSTACULO,
    PIXELS_POR_PASSO,
    PONTOS_POR_OBSTACULO_DESVIADO,
    RAIO_BOLA_VIDA,
    TAMANHO_FONTE,
    TAMANHO_FONTE_GRANDE,
    TIPO_CACTO,
    TIPOS_OBSTACULO,
    TITULO_JOGO,
    VELOCIDADE_INICIAL,
    VIDAS_INICIAIS,
    Y_BOLA_VIDA,
    Y_CHAO,
)
from src.dados import carregar_recorde, salvar_recorde
from src.entidades import Dino, Obstaculo
from src.funcoes import (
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
        """Cria a janela e o estado inicial.

        `caminho_recorde` pode ser trocado nos testes para não mexer no recorde real.
        """
        pygame.init()                                     # liga os módulos do Pygame
        self.tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))   # cria a janela
        pygame.display.set_caption(TITULO_JOGO)           # título da janela
        self.relogio = pygame.time.Clock()                # controla a velocidade (FPS)
        # [TELA] Fontes: None = fonte padrão do Pygame; os tamanhos vêm de
        # config.py (TAMANHO_FONTE e TAMANHO_FONTE_GRANDE).
        self.fonte = pygame.font.Font(None, TAMANHO_FONTE)           # textos normais
        self.fonte_grande = pygame.font.Font(None, TAMANHO_FONTE_GRANDE)    # títulos

        self.caminho_recorde = caminho_recorde
        self.recorde = carregar_recorde(caminho_recorde)  # [ARQUIVO] recorde salvo em disco
        # [TEMA-IA] Estado inicial do assistente (config.py: IA_ATIVA_INICIAL)
        self.ia_ativa = IA_ATIVA_INICIAL
        self.rodando = True                               # False encerra o programa
        self._resetar_partida()                           # cria dino, vidas, pontos...
        self.estado = ESTADO_MENU                         # começa na tela inicial

    # =========================================================================
    # ESTADO DA PARTIDA
    # =========================================================================

    def _resetar_partida(self):
        """Zera tudo o que pertence a uma partida (chamado a cada nova partida)."""
        self.dino = Dino()
        self.obstaculos = []                              # obstáculos na tela, em ordem de criação
        self.vidas = VIDAS_INICIAIS                       # [REGRA] vidas (começa com 3)
        self.pontos = 0
        # Bônus acumulado por obstáculos desviados (config.py: PONTOS_POR_OBSTACULO_DESVIADO)
        self.bonus_pontos = 0
        self.distancia = 0.0                              # pixels percorridos (gera os pontos)
        self.tempo = 0.0                                  # segundos de partida (gera a velocidade)
        self.velocidade = VELOCIDADE_INICIAL
        # Distância em que nascerá o próximo obstáculo (ver _gerar_obstaculos)
        self.distancia_proximo_obstaculo = DISTANCIA_PRIMEIRO_OBSTACULO
        self.novo_recorde = False                         # True se bateu o recorde nesta partida

    def iniciar_partida(self):
        """Começa (ou reinicia) uma partida."""
        self._resetar_partida()
        self.estado = ESTADO_JOGANDO

    def alternar_ia(self):
        """[TEMA-IA] Liga ou desliga o assistente de IA."""
        self.ia_ativa = not self.ia_ativa

    def _terminar_partida(self):
        """Encerra a partida e salva o recorde, se ele foi batido."""
        self.estado = ESTADO_FIM
        if self.pontos > self.recorde:
            self.recorde = self.pontos
            self.novo_recorde = True
            salvar_recorde(self.caminho_recorde, self.recorde)   # [ARQUIVO]

    # =========================================================================
    # TECLADO
    # =========================================================================

    def tratar_evento(self, evento):
        """[TECLA] Reage a um único evento (fechar a janela ou tecla pressionada).

        Teclas: ESC sai | A liga/desliga a IA | Enter inicia/reinicia |
                Espaço ou Seta para cima pula.
        A seta para baixo (abaixar) NÃO é tratada aqui: ela é lida a cada quadro
        em executar(), porque vale enquanto a tecla estiver segurada.
        """
        if evento.type == pygame.QUIT:                    # clicou no X da janela
            self.rodando = False
        elif evento.type == pygame.KEYDOWN:               # uma tecla acabou de ser apertada
            if evento.key == pygame.K_ESCAPE:
                self.rodando = False
            elif evento.key == pygame.K_a:
                self.alternar_ia()
            elif evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                if self.estado != ESTADO_JOGANDO:         # Enter só vale no menu e no fim
                    self.iniciar_partida()
            elif evento.key in (pygame.K_SPACE, pygame.K_UP):   # espaço ou seta para cima
                if self.estado == ESTADO_JOGANDO:         # só pula durante a partida
                    self.dino.pular()

    # =========================================================================
    # OBSTÁCULOS
    # =========================================================================

    def _criar_obstaculo(self):
        """[TEMA-IA] Cria um obstáculo aleatório já com a recomendação (certa ou errada) da IA.

        A recomendação é decidida AQUI, uma vez só, e fica guardada no obstáculo.
        Assim ela não "pisca" mudando de ideia enquanto o obstáculo se aproxima.
        """
        # Sorteia cacto ou pássaro com as chances de config.py (PESOS_OBSTACULO)
        tipo = random.choices(TIPOS_OBSTACULO, weights=PESOS_OBSTACULO)[0]
        errar = ia_vai_errar(random.random())             # sorteia se a IA vai errar
        return Obstaculo(tipo, recomendar_acao(tipo, errar))

    def _gerar_obstaculos(self):
        """[REGRA] Cria um novo obstáculo quando o dino percorre a distância planejada."""
        if self.distancia >= self.distancia_proximo_obstaculo:
            self.obstaculos.append(self._criar_obstaculo())
            # Sorteia a distância até o obstáculo seguinte (entre o mínimo e o máximo)
            self.distancia_proximo_obstaculo += random.randint(
                DISTANCIA_MIN_ENTRE_OBSTACULOS, DISTANCIA_MAX_ENTRE_OBSTACULOS
            )

    def _mover_obstaculos(self):
        """[REGRA] Move os obstáculos, tira vidas nas colisões e descarta os que saíram."""
        # list(...) faz uma cópia: não se deve remover itens de uma lista enquanto
        # se percorre a própria lista.
        for obstaculo in list(self.obstaculos):
            obstaculo.atualizar(self.velocidade)
            if self.dino.rect.colliderect(obstaculo.rect):    # as caixas se sobrepõem = bateu
                self.vidas = perder_vida(self.vidas)          # cada colisão custa uma vida
                self.obstaculos.remove(obstaculo)             # o obstáculo some ao bater
            elif obstaculo.saiu_da_tela():                    # passou pela esquerda
                self.obstaculos.remove(obstaculo)
                # Bônus por obstáculo desviado (config.py: PONTOS_POR_OBSTACULO_DESVIADO)
                self.bonus_pontos += PONTOS_POR_OBSTACULO_DESVIADO

    # =========================================================================
    # ATUALIZAÇÃO (um quadro da simulação)
    # =========================================================================

    def atualizar(self, abaixar):
        """[REGRA] Avança a simulação em um quadro (só quando a partida está em andamento).

        Parâmetro `abaixar`: True se a seta para baixo está pressionada neste quadro.
        """
        if self.estado != ESTADO_JOGANDO:                 # menu e fim de jogo ficam parados
            return
        self.dino.atualizar(abaixar)                      # gravidade, pulo e agachar
        self.tempo += 1 / FPS                             # cada quadro dura 1/FPS segundo
        self.velocidade = calcular_velocidade(self.tempo)         # o jogo acelera com o tempo
        self.distancia += self.velocidade                 # o cenário "anda" nesta velocidade
        # pontos = distância percorrida + bônus por obstáculos desviados
        self.pontos = calcular_pontos(self.distancia) + self.bonus_pontos
        self._gerar_obstaculos()
        self._mover_obstaculos()
        if fim_de_jogo(self.vidas):                       # acabaram as vidas?
            self._terminar_partida()

    # =========================================================================
    # DESENHO
    # =========================================================================

    def _texto(self, texto, fonte, cor, **posicao):
        """[TELA] Escreve um texto na tela.

        `posicao` é um argumento do Rect, por exemplo center=(400, 100) centraliza
        o texto nesse ponto e topleft=(20, 15) o ancora pelo canto superior esquerdo.
        """
        imagem = fonte.render(texto, True, cor)           # True = bordas suavizadas
        self.tela.blit(imagem, imagem.get_rect(**posicao))

    def _desenhar_cena(self):
        """[TELA] Desenha o chão, os obstáculos e o dino."""
        # Espessura da linha do chão vem de config.py (ESPESSURA_LINHA_CHAO)
        pygame.draw.line(self.tela, COR_TEXTO, (0, Y_CHAO), (LARGURA_TELA, Y_CHAO),
                         ESPESSURA_LINHA_CHAO)
        for obstaculo in self.obstaculos:
            # Cada obstáculo é um retângulo colorido conforme o tipo
            cor = COR_CACTO if obstaculo.tipo == TIPO_CACTO else COR_PASSARO
            pygame.draw.rect(self.tela, cor, obstaculo.rect)
        self._desenhar_dino()

    def _desenhar_dino(self):
        """[TELA] Desenha o dinossauro com formas simples, dentro do retângulo de colisão.

        Todas as medidas são relativas ao canto superior esquerdo do `rect` do dino:
        forma((x, y, largura, altura)) desenha um retângulo a x pixels da esquerda e
        y pixels do topo. Para mudar o visual, é só ajustar esses números.
        """
        x, y = self.dino.rect.topleft
        # Alterna as pernas a cada PIXELS_POR_PASSO percorridos (config.py); só no chão
        passo = self.dino.no_chao() and int(self.distancia // PIXELS_POR_PASSO) % 2 == 0

        def forma(retangulo):
            """Desenha um retângulo (x, y, largura, altura) relativo ao canto do dino."""
            pygame.draw.rect(self.tela, COR_DINO, (x + retangulo[0], y + retangulo[1],
                                                   retangulo[2], retangulo[3]))

        if self.dino.abaixado:
            # --- Dino abaixado (55 x 30): corpo deitado ---
            pygame.draw.polygon(self.tela, COR_DINO,                   # cauda (triângulo)
                                [(x + 10, y + 9), (x, y + 14), (x + 10, y + 20)])
            forma((8, 8, 32, 14))                                      # corpo deitado
            forma((36, 4, 19, 14))                                     # cabeça
            forma((14, 22, 7, 8 if passo else 5))                      # perna de trás
            forma((28, 22, 7, 5 if passo else 8))                      # perna da frente
            olho = (x + 47, y + 7, 4, 4)
        else:
            # --- Dino em pé (40 x 60) ---
            pygame.draw.polygon(self.tela, COR_DINO,                   # cauda (triângulo)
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
        """[TELA] Desenha pontos, recorde, vidas e a recomendação da IA."""
        self._texto(f"Pontos: {self.pontos}", self.fonte, COR_TEXTO, topleft=(20, 15))
        self._texto(f"Recorde: {self.recorde}", self.fonte, COR_TEXTO, topleft=(20, 42))
        # Uma bolinha por vida: vermelha = restante, cinza = perdida.
        # Posição, espaçamento e raio vêm de config.py (ESPACO_ENTRE_VIDAS,
        # Y_BOLA_VIDA, RAIO_BOLA_VIDA).
        for i in range(VIDAS_INICIAIS):
            cor = COR_VIDA_CHEIA if i < self.vidas else COR_VIDA_VAZIA
            pos_x = LARGURA_TELA - ESPACO_ENTRE_VIDAS - i * ESPACO_ENTRE_VIDAS
            pygame.draw.circle(self.tela, cor, (pos_x, Y_BOLA_VIDA), RAIO_BOLA_VIDA)
        # [TEMA-IA] Mensagem do assistente no topo da tela
        if self.ia_ativa:
            alvo = proximo_obstaculo(self.obstaculos, self.dino.rect)
            mensagem = f"IA recomenda: {alvo.recomendacao}" if alvo else "IA: sem obstáculos"
        else:
            mensagem = "IA desligada (A para ligar)"
        self._texto(mensagem, self.fonte, COR_IA, center=(LARGURA_TELA // 2, 28))

    def _desenhar_menu(self):
        """[TELA] Tela inicial com título e lista de controles."""
        self._texto("Dino AI - Confie ou Desvie", self.fonte_grande, COR_TEXTO,
                    center=(LARGURA_TELA // 2, 110))
        # [TECLA] Texto dos controles mostrado ao jogador (mude aqui se mudar as teclas)
        linhas = [
            "Espaço ou Seta para cima: pular",
            "Seta para baixo: abaixar",
            "A: ligar/desligar a IA (ela pode errar!)",
            "Enter: iniciar      ESC: sair",
        ]
        for i, linha in enumerate(linhas):
            # Cada linha fica 30 pixels abaixo da anterior
            self._texto(linha, self.fonte, COR_TEXTO, center=(LARGURA_TELA // 2, 170 + i * 30))

    def _desenhar_fim(self):
        """[TELA] Tela de fim de jogo: pontos, aviso de recorde e como recomeçar."""
        self._texto("Fim de jogo", self.fonte_grande, COR_VIDA_CHEIA,
                    center=(LARGURA_TELA // 2, 120))
        self._texto(f"Pontos: {self.pontos}", self.fonte, COR_TEXTO,
                    center=(LARGURA_TELA // 2, 170))
        if self.novo_recorde:
            self._texto("Novo recorde!", self.fonte, COR_IA, center=(LARGURA_TELA // 2, 200))
        self._texto("Enter: jogar de novo", self.fonte, COR_TEXTO,
                    center=(LARGURA_TELA // 2, 240))

    def desenhar(self):
        """[TELA] Desenha o quadro completo conforme o estado atual."""
        self.tela.fill(COR_FUNDO)                         # apaga o quadro anterior
        self._desenhar_cena()                             # a cena aparece em todos os estados
        self._desenhar_hud()
        if self.estado == ESTADO_MENU:                    # textos por cima, conforme o estado
            self._desenhar_menu()
        elif self.estado == ESTADO_FIM:
            self._desenhar_fim()
        pygame.display.flip()                             # mostra o quadro pronto na janela

    # =========================================================================
    # LOOP PRINCIPAL
    # =========================================================================

    def executar(self):
        """Loop principal: eventos -> atualizar -> desenhar, até o jogador sair."""
        while self.rodando:
            self.relogio.tick(FPS)                        # espera para manter FPS quadros/segundo
            for evento in pygame.event.get():             # todos os eventos desde o último quadro
                self.tratar_evento(evento)
            # [TECLA] Seta para baixo: lida a cada quadro, vale enquanto estiver segurada
            self.atualizar(pygame.key.get_pressed()[pygame.K_DOWN])
            self.desenhar()
        pygame.quit()                                     # fecha a janela ao sair
