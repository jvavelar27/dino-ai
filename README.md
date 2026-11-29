# Dino AI — Confie ou Desvie

Projeto final da disciplina de Introdução a Algoritmos/Programação, desenvolvido com Python e Pygame.
Tema: **Inteligência Artificial no Cotidiano: Aplicações e Uso Responsável**.

## Integrantes do grupo

- Flávio Caetano
- Lucas Albuquerque
- Gabriel Castro
- João Vitor Avelar

## Descrição do jogo

Dino AI é um arcade de corrida infinita (*endless runner*) inspirado no jogo do dinossauro do navegador, com gráficos e código próprios. O dinossauro corre sozinho e o jogador pula cactos e se abaixa para fugir de pássaros.

Um assistente de **IA simulada** (regras simples, sem IA real) recomenda "PULAR" ou "ABAIXAR" para o próximo obstáculo, mas cerca de **30% das recomendações são propositalmente erradas**. O jogo trata da **confiabilidade de recomendações automáticas e da supervisão humana**: seguir a IA sem conferir faz o jogador perder vidas, e a decisão final é sempre dele.

## Objetivo do jogador

Sobreviver o maior tempo possível, somar pontos pela distância percorrida e superar o próprio recorde, decidindo quando confiar ou não nas recomendações da IA.

## Regras do jogo

- O dinossauro corre automaticamente; o jogador pode pular (cactos) ou abaixar (pássaros).
- O jogador começa com **três vidas**, e cada colisão retira uma vida.
- A pontuação cresce com a distância, e a velocidade aumenta com o tempo.
- O assistente de IA simulada recomenda uma ação, mas pode errar; a decisão é sempre do jogador.
- A partida termina quando as três vidas acabam; superar o recorde é a meta de cada partida.

## Controles

- Espaço ou seta para cima: pular
- Seta para baixo (segurar): abaixar
- A: ligar/desligar o assistente de IA
- Enter: iniciar ou reiniciar a partida
- ESC: sair do jogo

## Como executar o projeto

Descompacte o arquivo `.zip`, abra um terminal dentro da pasta do projeto e execute:

```bash
pip install -r requirements.txt
python main.py
```

O jogo foi testado com Python 3.12 e Pygame 2.6.

## Como executar os testes

```bash
python -m pytest
```

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte do jogo.
  - `config.py`: constantes (tela, cores, física, dificuldade, taxa de erro da IA).
  - `funcoes.py`: regras do jogo em funções puras (pontos, velocidade, vidas, IA).
  - `entidades.py`: classes `Dino` e `Obstaculo`.
  - `dados.py`: leitura e gravação do recorde.
  - `jogo.py`: classe `Jogo` (estado, teclas, loop e desenho da tela).
- `assets/`: imagens, fontes e sons (hoje vazias: o jogo não usa arquivos externos).
- `data/`: arquivos que o jogo grava (`recorde.txt`).
- `tests/`: testes unitários com `pytest`.
- `docs/`: documentação do projeto, incluindo a proposta (`docs/proposta.md`).

Cada pasta tem um `README.md` explicando o seu conteúdo.

## Como encontrar e mudar as coisas

Os comentários do código usam **etiquetas** para facilitar a busca (Ctrl+F no editor):

| Etiqueta | Onde aparece | O que marca |
|---|---|---|
| `[AJUSTE]` | `src/config.py` | Valores que podem ser trocados livremente. |
| `[REGRA]` | `funcoes.py`, `entidades.py`, `jogo.py` | Regras do jogo. |
| `[TECLA]` | `src/jogo.py` | Controles do teclado. |
| `[TELA]` | `src/jogo.py` | Desenho e textos na tela. |
| `[TEMA-IA]` | `config.py`, `funcoes.py`, `jogo.py` | Assistente de IA simulada. |
| `[ARQUIVO]` | `dados.py`, `jogo.py` | Leitura e gravação do recorde. |

Exemplos do que mudar e onde:

| Quero... | Vá em... |
|---|---|
| Mais ou menos vidas | `VIDAS_INICIAIS` em `src/config.py` |
| Jogo mais rápido ou mais lento | `VELOCIDADE_INICIAL`, `VELOCIDADE_MAXIMA`, `AUMENTO_VELOCIDADE_POR_SEGUNDO` em `src/config.py` |
| IA mais ou menos confiável | `TAXA_ERRO_IA` em `src/config.py` |
| Obstáculos mais próximos | `DISTANCIA_MIN_ENTRE_OBSTACULOS` e `DISTANCIA_MAX_ENTRE_OBSTACULOS` em `src/config.py` |
| Pulo mais alto | `FORCA_PULO` e `GRAVIDADE` em `src/config.py` |
| Como os pontos são calculados | `calcular_pontos` em `src/funcoes.py` |
| Trocar as teclas | `tratar_evento` e `executar` em `src/jogo.py` |
| Mudar o visual do dino | `_desenhar_dino` em `src/jogo.py` |
| Mudar textos das telas | `_desenhar_menu`, `_desenhar_fim` e `_desenhar_hud` em `src/jogo.py` |

## Recursos externos

| Recurso | Uso | Licença |
|---|---|---|
| [Python](https://www.python.org/) | Linguagem do projeto | PSF License |
| [Pygame](https://www.pygame.org/) | Janela, gráficos, teclado e loop do jogo | LGPL |
| [pytest](https://pytest.org/) | Testes automáticos | MIT |
| Jogo do dinossauro do Google Chrome | Apenas inspiração para a ideia; nenhum código ou arte foi reaproveitado | — |
| Claude (Anthropic), assistente de IA generativa | Apoio na escrita do código, dos testes e da documentação | — |

O jogo não usa imagens, sons ou fontes externos: os desenhos são feitos pelo código e o texto usa a fonte padrão do Pygame.
