"""Persistência do recorde: leitura e gravação em arquivo de texto.

QUANDO MEXER NESTE ARQUIVO
    Para mudar o que é salvo em disco (por exemplo, trocar o recorde único por um
    ranking com várias pontuações). O caminho do arquivo fica em config.py
    (CAMINHO_RECORDE). Quem chama estas funções é a classe Jogo (src/jogo.py).

ETIQUETAS PARA BUSCA (Ctrl+F)
    [ARQUIVO]  leitura ou escrita em arquivo.
"""
from pathlib import Path


def carregar_recorde(caminho):
    """[ARQUIVO] Lê o recorde salvo; devolve 0 se o arquivo não existir ou for inválido.

    Casos tratados (todos devolvem 0, em vez de derrubar o jogo):
        - arquivo inexistente (primeira vez que se joga);
        - arquivo vazio;
        - texto que não é número (ex.: "abc");
        - número negativo.
    """
    try:
        # read_text() abre, lê e fecha o arquivo; strip() tira espaços e quebras de linha
        texto = Path(caminho).read_text(encoding="utf-8").strip()
        return max(0, int(texto))          # int() falha com ValueError se não for número
    except (OSError, ValueError):          # OSError: arquivo ausente ou sem acesso
        return 0


def salvar_recorde(caminho, pontos):
    """[ARQUIVO] Grava o recorde no arquivo, criando a pasta se ela não existir."""
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)   # cria a pasta `data/` se faltar
    caminho.write_text(str(pontos), encoding="utf-8")   # o arquivo guarda só o número
