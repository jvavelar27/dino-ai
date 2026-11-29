"""Ponto de entrada do jogo Dino AI.

Como executar (na pasta raiz do projeto):
    python main.py

Este arquivo só liga o jogo. Tudo o que importa está em `src/`
(veja `src/README.md` para o mapa dos arquivos).
"""
from src.jogo import Jogo


# Só executa quando o arquivo é rodado diretamente (e não quando é importado por testes)
if __name__ == "__main__":
    Jogo().executar()    # cria o jogo e roda o loop principal até o jogador sair
