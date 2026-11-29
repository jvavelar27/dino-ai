# src/

Código-fonte do jogo. Cada arquivo tem uma responsabilidade:

| Arquivo | O que tem | Mexa aqui quando quiser... |
|---|---|---|
| `config.py` | Constantes: tela, cores, física, dificuldade, IA. | Ajustar valores (velocidade, vidas, taxa de erro da IA...). |
| `funcoes.py` | Regras do jogo em funções puras (sem Pygame). | Mudar pontuação, velocidade, vidas ou a lógica da IA. |
| `entidades.py` | Classes `Dino` e `Obstaculo` (posição, física, colisão). | Mudar o pulo, o tamanho ou o comportamento dos personagens. |
| `dados.py` | Leitura e gravação do recorde em arquivo. | Mudar o que é salvo em disco. |
| `jogo.py` | Classe `Jogo`: estado, teclas, loop e desenho da tela. | Mudar teclas, textos, cores de desenho e telas. |

Dica: os comentários usam etiquetas para facilitar a busca (Ctrl+F). Veja a lista na seção
"Como encontrar e mudar as coisas" do `README.md` da raiz.
