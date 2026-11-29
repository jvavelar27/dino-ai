# data/

Arquivos que o jogo lê e grava enquanto roda.

| Arquivo | Para que serve | Quem mexe |
|---|---|---|
| `recorde.txt` | Maior pontuação já feita (um número inteiro). | Criado e atualizado pelo jogo (`src/dados.py`). |

- O `recorde.txt` é pessoal de cada computador e **não é enviado ao GitHub** (está no
  `.gitignore`). Se o arquivo não existir ou estiver inválido, o recorde começa em 0.
- Para zerar o recorde, apague o `recorde.txt`.
