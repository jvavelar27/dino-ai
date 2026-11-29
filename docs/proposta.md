# Proposta do Projeto — Dino AI: Confie ou Desvie

## 1. Integrantes do grupo

- Flávio Caetano
- Lucas Albuquerque
- Gabriel Castro
- João Vitor Avelar

## 2. Tema específico relacionado à IA

**Confiabilidade de recomendações automáticas e supervisão humana.**

Assistentes e sistemas inteligentes dão sugestões que parecem seguras, mas podem estar erradas.
O jogo trata desse recorte: o jogador recebe recomendações de uma IA simulada, sabendo que parte
delas está errada, e precisa decidir quando confiar e quando conferir por conta própria.

## 3. Aspecto de uso responsável

**Confiabilidade e análise crítica dos resultados** (com supervisão humana).

A mensagem do jogo é que a decisão final é sempre da pessoa. Seguir uma recomendação sem
conferir pode ter consequências (no jogo, perder vidas), e a IA pode ser ligada ou desligada
pelo jogador, que passa a se responsabilizar por suas escolhas.

## 4. Integração com a jogabilidade

- A IA simulada mostra na tela, para o próximo obstáculo, a recomendação **"PULAR"** ou
  **"ABAIXAR"**.
- Cerca de **30% das recomendações são propositalmente erradas** (mandar pular diante de um
  pássaro, ou abaixar diante de um cacto). Quem segue uma recomendação errada colide e perde
  uma vida.
- A IA pode ser ligada e desligada com a tecla **A**, e a decisão de seguir ou não a
  recomendação é sempre do jogador.
- A recomendação é decidida quando o obstáculo é criado e não muda depois, como acontece com
  uma previsão feita por um sistema automático.

## 5. Estilo do jogo

Arcade de corrida infinita (*endless runner*) com desvio de obstáculos, inspirado no jogo do
dinossauro do navegador. Gráficos e código próprios.

## 6. Objetivos

- Sobreviver o maior tempo possível.
- Somar pontos pela distância percorrida.
- Superar o próprio recorde (salvo em arquivo).
- Decidir quando confiar ou não nas recomendações da IA.

## 7. Regras

- O dinossauro corre automaticamente; o jogador pula (cactos) ou se abaixa (pássaros).
- O jogador começa com **3 vidas**; cada colisão retira uma vida e remove o obstáculo atingido.
- A pontuação cresce com a distância percorrida (1 ponto a cada 10 pixels).
- A velocidade aumenta com o tempo, até um limite.
- O assistente de IA simulada recomenda uma ação, mas pode errar.
- O recorde é salvo em `data/recorde.txt` quando é superado.

## 8. Condições de vitória e derrota

- **Derrota:** a partida termina quando as três vidas acabam.
- **Vitória:** não há uma vitória final, por ser um jogo de corrida infinita. A meta de cada
  partida é **superar o recorde**, e o jogo avisa "Novo recorde!" quando isso acontece.

## 9. Elementos do jogo

- **Dino:** personagem controlado pelo jogador.
- **Cacto:** obstáculo no chão, que se evita pulando.
- **Pássaro:** obstáculo no ar, que se evita abaixando.
- **Assistente de IA:** texto azul no topo com a recomendação para o próximo obstáculo.
- **Interface:** pontos, recorde e três bolinhas de vida.
- **Telas:** menu inicial, partida e fim de jogo.

## 10. Controles

| Tecla | Ação |
|---|---|
| Espaço ou seta para cima | Pular |
| Seta para baixo (segurar) | Abaixar |
| A | Ligar/desligar o assistente de IA |
| Enter | Iniciar ou reiniciar a partida |
| ESC | Sair do jogo |

## 11. Organização inicial do código

O projeto segue a estrutura do template da disciplina:

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Ponto de entrada. |
| `src/config.py` | Constantes (tela, física, dificuldade, taxa de erro da IA). |
| `src/funcoes.py` | Regras em funções puras: pontos, velocidade, vidas e recomendação da IA. |
| `src/entidades.py` | Classes `Dino` e `Obstaculo`. |
| `src/dados.py` | Leitura e gravação do recorde em arquivo. |
| `src/jogo.py` | Classe `Jogo`: estado, teclas, loop principal e desenho. |
| `tests/` | Testes com `pytest` para regras, entidades, arquivos e estados do jogo. |

Conceitos da disciplina usados: variáveis, condicionais, laços, listas (obstáculos),
dicionários (dimensões dos obstáculos), tuplas, funções, modularização, arquivos
(recorde), documentação (docstrings e README) e testes.

## 12. Recursos utilizados

- Python 3 e a biblioteca **Pygame** (gráficos, teclado e loop do jogo).
- **pytest** (testes).
- Nenhuma imagem, som ou fonte externa: os desenhos são feitos pelo código e o texto usa a
  fonte padrão do Pygame.

## 13. Dificuldades previstas e enfrentadas

- Equilibrar a dificuldade: altura do pulo, velocidade e distância entre obstáculos precisam
  permitir sempre uma jogada possível.
- Fazer a caixa de colisão do dino abaixado passar por baixo do pássaro, mas não do cacto.
- Tornar a IA simulada confiável o bastante para ser útil e errada o bastante para exigir
  atenção do jogador.
- Testar um jogo gráfico: separar as regras em funções puras e rodar o Pygame sem janela.

## 14. Escopo mínimo

Dino que pula e se abaixa, cactos e pássaros, 3 vidas, pontuação por distância, velocidade
crescente, IA simulada que recomenda e erra, menu e tela de fim de jogo, recorde em arquivo e
testes das regras.

## 15. Melhorias possíveis

- Estatísticas ao fim da partida: quantas vezes o jogador seguiu a IA e quantas ela errou.
- Bônus de pontos ao contrariar uma recomendação errada.
- Ranking com as melhores pontuações em arquivo.
- Imagens (sprites) e sons.
- Mais tipos de obstáculos e pausa na partida.

## 16. Declaração de originalidade

O jogo foi inspirado na ideia do jogo do dinossauro do navegador (Google Chrome), mas o código,
os desenhos, as regras e o tema de IA e uso responsável foram desenvolvidos para este projeto.
Não foi copiado código de tutoriais, repositórios ou de jogos de semestres anteriores, e nenhum
recurso visual ou sonoro externo foi utilizado. O código foi escrito com auxílio de uma
ferramenta de IA generativa (Claude, da Anthropic), e os integrantes do grupo devem ser
capazes de explicar o funcionamento do projeto.
