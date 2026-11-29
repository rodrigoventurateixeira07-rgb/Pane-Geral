"""Recorde local; falha de escrita não impede jogar."""


def carregar_recorde(caminho):
    try:
        return max(0, int(caminho.read_text(encoding="utf-8").strip()))
    except (OSError, ValueError, UnicodeError):
        return 0


def salvar_recorde(caminho, pontuacao):
    """Preserva o maior valor e devolve se foi possível gravá-lo."""
    try:
        maior = max(carregar_recorde(caminho), pontuacao)
        caminho.parent.mkdir(parents=True, exist_ok=True)
        temporario = caminho.with_suffix(".tmp")
        temporario.write_text(str(maior), encoding="utf-8")
        temporario.replace(caminho)
        return True
    except OSError:
        return False
