"""Configuração dos testes: roda o Pygame sem abrir janela nem tocar áudio."""
import os

# Precisa ser definido ANTES de o Pygame ser importado pelos testes
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
