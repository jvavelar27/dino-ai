# tests/

Testes automáticos com `pytest`. Para rodar, na pasta raiz do projeto:

```bash
python -m pytest
```

| Arquivo | O que testa |
|---|---|
| `test_logica.py` | Regras puras de `src/funcoes.py`: pontos, velocidade, vidas e IA. |
| `test_entidades.py` | `Dino` e `Obstaculo`: pulo, agachar, movimento e colisões. |
| `test_dados.py` | Leitura e gravação do recorde em arquivo. |
| `test_jogo.py` | Classe `Jogo`: 3 vidas, estados, teclas, fim de jogo e recorde. |
| `conftest.py` | Configuração: roda o Pygame sem abrir janela. |
