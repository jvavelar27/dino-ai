# Dino AI — Confie ou Desvie

Projeto final da disciplina de Introdução a Algoritmos/Programação, desenvolvido com Python e Pygame.

Este repositório parte do template da disciplina. Nesta etapa (Ponto de controle 01) ele contém a proposta do grupo em `docs/proposta.MD` e a base funcional original do template; o jogo Dino AI será desenvolvido sobre essa base nas próximas entregas.

## Integrantes do grupo

- Flávio Caetano
- Lucas Albuquerque
- Gabriel Castro
- João Vitor Avelar

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/`: código-fonte principal do jogo (loop, regras, sprites e dados).
- `assets/`: imagens, fontes e sons.
- `data/`: arquivos persistentes (recorde/ranking).
- `tests/`: testes unitários com `pytest`.
- `docs/`: documentação do projeto, incluindo proposta inicial.

## Descrição do jogo

Dino AI é um arcade de corrida infinita (endless runner) inspirado no jogo do dinossauro do navegador, com gráficos e código próprios. O dinossauro corre sozinho e o jogador pula cactos e se abaixa para fugir de pássaros. Um assistente de IA simulada (regras simples, sem IA real) recomenda "PULAR" ou "ABAIXAR" para o próximo obstáculo, mas parte das recomendações é propositalmente errada. O tema é Inteligência Artificial no Cotidiano, com o recorte de confiabilidade de recomendações automáticas e supervisão humana: o jogador precisa conferir antes de seguir a IA.

## Objetivo do jogador

Sobreviver o maior tempo possível, somar pontos pela distância percorrida e superar o próprio recorde, decidindo quando confiar ou não nas recomendações da IA.

## Regras do jogo

- O dinossauro corre automaticamente; o jogador pode pular (cactos) ou abaixar (pássaros).
- O jogador começa com três vidas, e cada colisão retira uma vida.
- A pontuação cresce com a distância, e a velocidade aumenta com o tempo.
- O assistente de IA simulada recomenda uma ação, mas pode errar; a decisão é sempre do jogador.
- A partida termina quando as três vidas acabam; superar o recorde é a meta de cada partida.

## Controles

- Espaço ou seta para cima: pular
- Seta para baixo: abaixar
- A: ligar/desligar o assistente de IA
- Enter: iniciar ou reiniciar a partida
- ESC: sair do jogo

## Como executar o projeto

### 1. Descompactar e instalar

Descompacte o arquivo `.zip`, abra um terminal dentro da pasta do projeto e execute:

```bash
pip install -r requirements.txt
python main.py
```

## Como executar os testes

```bash
python -m pytest
```

## Checklist mínimo para entrega

- Preencher este README com nome final, descrição real, regras e controles do jogo.
- Atualizar `docs/proposta.MD` com a proposta do grupo.
- Garantir que o jogo executa com `python main.py`.
- Garantir que os testes passam com `pytest`.

## Observações para os alunos

- Mantenham o código organizado em módulos pequenos e com responsabilidade clara.
- Comentem partes importantes da lógica, principalmente regras do jogo.
- Registrem decisões técnicas no README do grupo ao longo do desenvolvimento.
