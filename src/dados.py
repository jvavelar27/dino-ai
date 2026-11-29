"""Persistência do recorde em arquivo de texto."""
from pathlib import Path


def carregar_recorde(caminho):
    """Lê o recorde salvo; devolve 0 se o arquivo não existir ou for inválido."""
    try:
        texto = Path(caminho).read_text(encoding="utf-8").strip()
        return max(0, int(texto))            # nunca aceita recorde negativo
    except (OSError, ValueError):            # arquivo ausente/ilegível ou texto não numérico
        return 0


def salvar_recorde(caminho, pontos):
    """Grava o recorde, criando a pasta se ela ainda não existir."""
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(str(pontos), encoding="utf-8")
