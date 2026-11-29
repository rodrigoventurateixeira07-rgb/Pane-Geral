"""Carregamento tolerante a computadores sem dispositivo de áudio."""
import pygame
from src.config import PASTA_SONS


def carregar_sons():
    sons = {}
    try:
        if not pygame.mixer.get_init():
            pygame.mixer.init()
    except pygame.error:
        return sons
    for nome in ("tiro", "acerto", "erro", "dano", "vitoria", "derrota"):
        try:
            som = pygame.mixer.Sound(str(PASTA_SONS / (nome + ".wav")))
            som.set_volume(0.22)
            sons[nome] = som
        except (pygame.error, OSError):
            pass
    return sons


def tocar_eventos(sons, eventos, silenciado=False):
    if not silenciado:
        for nome in eventos:
            if nome in sons:
                sons[nome].play()
    eventos.clear()
