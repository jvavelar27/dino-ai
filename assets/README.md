# assets/

Arquivos de mídia do jogo, separados por tipo:

- `imagens/`: sprites e imagens.
- `sons/`: efeitos sonoros e músicas.
- `fontes/`: fontes de texto (`.ttf`).

**Estado atual:** o jogo ainda não usa arquivos externos. O dinossauro, os obstáculos
e a interface são desenhados direto pelo código (retângulos e polígonos do Pygame, em
`src/jogo.py` e `src/config.py`), e o texto usa a fonte padrão do Pygame.

Se um recurso externo for adicionado, registre a origem e a licença na seção
"Recursos externos" do `README.md` da raiz.
