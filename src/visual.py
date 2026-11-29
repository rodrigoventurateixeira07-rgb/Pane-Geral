"""Desenhos próprios com Pygame, sem imagens ou fontes externas."""
import math

import pygame

from src import config as c
from src.funcoes import resumir_desempenho

PAINEL = (27, 37, 46)
BORDA = (49, 65, 76)
SUAVE = (146, 165, 179)


def texto(tela, fontes, mensagem, posicao, cor=c.COR_TEXTO, tamanho="normal", centro=False):
    imagem = fontes[tamanho].render(str(mensagem), True, cor)
    rect = imagem.get_rect(center=posicao) if centro else imagem.get_rect(topleft=posicao)
    tela.blit(imagem, rect)


def painel(tela, rect, cor=PAINEL):
    pygame.draw.rect(tela, cor, rect, border_radius=12)
    pygame.draw.rect(tela, BORDA, rect, width=1, border_radius=12)


def desenhar_robo(tela, rect, tipo):
    """Cor e símbolo redundantes: hostil tem X; manutenção tem +."""
    cor = c.COR_HOSTIL if tipo == "hostil" else c.COR_INOCENTE
    pygame.draw.rect(tela, (9, 15, 21), rect.move(0, 4), border_radius=6)
    pygame.draw.rect(tela, (43, 53, 64), rect, border_radius=6)
    pygame.draw.rect(tela, cor, rect, width=2, border_radius=6)
    x, y = rect.center
    pygame.draw.line(tela, cor, (x, rect.top - 4), (x, rect.top), 2)
    pygame.draw.circle(tela, cor, (x, rect.top - 4), 2)
    if tipo == "hostil":
        pygame.draw.line(tela, cor, (x - 5, y - 5), (x + 5, y + 5), 3)
        pygame.draw.line(tela, cor, (x + 5, y - 5), (x - 5, y + 5), 3)
    else:
        pygame.draw.line(tela, cor, (x - 6, y), (x + 6, y), 3)
        pygame.draw.line(tela, cor, (x, y - 6), (x, y + 6), 3)


def desenhar_arena(tela, partida, fontes):
    arena = pygame.Rect(12, c.TOPO_ARENA, c.LARGURA_TELA - 24, c.BASE_ARENA - c.TOPO_ARENA)
    pygame.draw.rect(tela, (21, 30, 37), arena, border_radius=10)
    anterior = tela.get_clip()
    tela.set_clip(arena)
    for x in range(12, c.LARGURA_TELA, 48):
        pygame.draw.line(tela, c.COR_GRADE, (x, arena.top), (x, arena.bottom))
    for y in range(arena.top, arena.bottom, 48):
        pygame.draw.line(tela, c.COR_GRADE, (arena.left, y), (arena.right, y))
    for x in (36, 900):
        for y in (arena.top + 25, arena.bottom - 40):
            pygame.draw.rect(tela, BORDA, (x, y, 24, 16), width=1, border_radius=3)
    for robo in partida["robos"]:
        rect = robo["rect"]
        desenhar_robo(tela, rect, robo["tipo"])
        rotulo = "IA: AMEAÇA" if robo["classificacao"] == "hostil" else "IA: SEGURO"
        cor = c.COR_ALERTA if robo["classificacao"] == "hostil" else SUAVE
        imagem = fontes["pequena"].render(rotulo, True, cor)
        # O rótulo permanece dentro da arena inclusive nas quatro bordas.
        posicao = imagem.get_rect(midbottom=(rect.centerx, rect.top - 7))
        if posicao.top < arena.top + 3:
            posicao.top = rect.bottom + 5
        posicao.clamp_ip(arena.inflate(-6, -6))
        pygame.draw.rect(tela, c.COR_FUNDO, posicao.inflate(6, 2), border_radius=3)
        tela.blit(imagem, posicao)
    for tiro in partida["tiros"]:
        pygame.draw.circle(tela, (101, 91, 53), tiro["rect"].center, 6)
        pygame.draw.circle(tela, c.COR_TIRO, tiro["rect"].center, 3)
    jogador = partida["jogador"]
    if partida["protecao"] > 0:
        pygame.draw.circle(tela, c.COR_JOGADOR, jogador.center, 26, width=2)
    pygame.draw.rect(tela, (8, 17, 23), jogador.move(0, 4), border_radius=9)
    pygame.draw.rect(tela, c.COR_JOGADOR, jogador, border_radius=9)
    pygame.draw.rect(tela, (220, 239, 247), (jogador.x + 7, jogador.y + 5, 20, 8), border_radius=3)
    pygame.draw.rect(tela, (26, 61, 81), (jogador.x + 9, jogador.y + 20, 16, 8), border_radius=3)
    mira = pygame.Vector2(pygame.mouse.get_pos()) - pygame.Vector2(jogador.center)
    if mira.length_squared():
        ponta = pygame.Vector2(jogador.center) + mira.normalize() * 25
        pygame.draw.line(tela, c.COR_TEXTO, jogador.center, ponta, 5)
    tela.set_clip(anterior)
    pygame.draw.rect(tela, BORDA, arena, width=1, border_radius=10)


def desenhar_hud(tela, partida, fontes, recorde):
    texto(tela, fontes, "PANE GERAL", (22, 14), tamanho="media")
    texto(tela, fontes, "FÁBRICA 07 / SUPERVISÃO HUMANA", (23, 49), SUAVE, "pequena")
    for x, rotulo, valor, cor in (
        (348, "PONTOS", str(partida["pontos"]), c.COR_TEXTO),
        (486, "VIDAS", str(partida["vidas"]) + " / 3", c.COR_HOSTIL),
        (626, "TEMPO", str(math.ceil(c.DURACAO_PARTIDA - partida["decorrido"])) + "s", c.COR_ALERTA),
        (784, "RECORDE", str(recorde), c.COR_INOCENTE),
    ):
        texto(tela, fontes, rotulo, (x, 13), SUAVE, "pequena")
        texto(tela, fontes, valor, (x, 34), cor, "media")
    pygame.draw.rect(tela, BORDA, (22, 78, 916, 5), border_radius=2)
    largura = round(916 * max(0, 1 - partida["decorrido"] / c.DURACAO_PARTIDA))
    if largura:
        pygame.draw.rect(tela, c.COR_ALERTA, (22, 78, largura, 5), border_radius=2)
    texto(tela, fontes, "X Hostil: +10   |   + Manutenção: -10   |   O rótulo da IA pode errar.",
          (23, 90), SUAVE, "pequena")
    texto(tela, fontes, "WASD / setas: mover    •    Clique: disparar    •    P: pausa    •    M: som    •    Esc: sair",
          (22, 616), SUAVE, "pequena")
    texto(tela, fontes, "Som: " + partida.get("som_status", "ligado"),
          (872, 624), SUAVE, "pequena", True)
    if partida["aviso_tempo"] > 0:
        texto(tela, fontes, partida["aviso"], (480, 581), c.COR_ALERTA, centro=True)


def escurecer(tela):
    camada = pygame.Surface(tela.get_size(), pygame.SRCALPHA)
    camada.fill((5, 10, 16, 212))
    tela.blit(camada, (0, 0))


def desenhar_menu(tela, fontes):
    escurecer(tela)
    painel(tela, (110, 76, 740, 488))
    texto(tela, fontes, "UM TURNO. TRÊS VIDAS. NEM TODO ALERTA É VERDADE.",
          (480, 109), c.COR_ALERTA, "pequena", True)
    texto(tela, fontes, "PANE GERAL", (480, 166), tamanho="grande", centro=True)
    texto(tela, fontes, "Sobreviva por 60 segundos na fábrica em pane.", (480, 217), centro=True)
    pygame.draw.line(tela, BORDA, (150, 248), (810, 248))
    desenhar_robo(tela, pygame.Rect(158, 274, 34, 34), "hostil")
    texto(tela, fontes, "HOSTIL / +10", (211, 272), c.COR_HOSTIL)
    texto(tela, fontes, "Vermelho, símbolo X. Persegue e causa dano.", (211, 298), SUAVE, "pequena")
    desenhar_robo(tela, pygame.Rect(158, 330, 34, 34), "inocente")
    texto(tela, fontes, "MANUTENÇÃO / -10", (211, 328), c.COR_INOCENTE)
    texto(tela, fontes, "Verde, símbolo +. Circula e não ataca.", (211, 354), SUAVE, "pequena")
    texto(tela, fontes, "A IA acerta cerca de 75% dos rótulos. Confira cor e comportamento.",
          (480, 400), c.COR_ALERTA, "pequena", True)
    texto(tela, fontes, "WASD / setas: mover   •   Mouse: mirar   •   Clique: disparar",
          (480, 433), SUAVE, "pequena", True)
    painel(tela, (270, 472, 420, 50), (37, 65, 72))
    texto(tela, fontes, "ENTER  /  INICIAR TURNO", (480, 498), centro=True)
    texto(tela, fontes, "P: pausa   •   M: som   •   Esc: sair", (480, 544), SUAVE, "pequena", True)


def desenhar_pausa(tela, fontes):
    escurecer(tela)
    painel(tela, (210, 210, 540, 220))
    texto(tela, fontes, "TURNO PAUSADO", (480, 260), tamanho="media", centro=True)
    texto(tela, fontes, "O tempo e a fábrica estão parados.", (480, 308), SUAVE, centro=True)
    texto(tela, fontes, "P: continuar   •   Esc: sair", (480, 370), c.COR_ALERTA, centro=True)


def desenhar_resultado(tela, partida, fontes, recorde):
    escurecer(tela)
    painel(tela, (110, 56, 740, 528))
    venceu = partida["estado"] == "vitoria"
    cor = c.COR_INOCENTE if venceu else c.COR_HOSTIL
    texto(tela, fontes, "TURNO CONCLUÍDO" if venceu else "PANE TOTAL", (480, 103), cor, "media", True)
    texto(tela, fontes, f'{partida["pontos"]} PONTOS', (480, 160), tamanho="grande", centro=True)
    texto(tela, fontes, f'Tempo ativo: {partida["decorrido"]:.1f}s  •  Recorde da sessão: {recorde}',
          (480, 205), SUAVE, "pequena", True)
    e = partida["estatisticas"]
    r = resumir_desempenho(e)
    atingidos = e["hostis_atingidos"] + e["inocentes_atingidos"]
    metricas = [
        ("HOSTIS NEUTRALIZADOS", e["hostis_atingidos"], c.COR_INOCENTE),
        ("INOCENTES ATINGIDOS", e["inocentes_atingidos"], c.COR_HOSTIL),
        ("PRECISÃO DOS TIROS", f'{r["precisao"]}%' if e["disparos"] else "SEM DISPAROS", c.COR_TEXTO),
        ("DECISÕES CORRETAS", f'{r["decisoes"]}%' if atingidos else "SEM ACERTOS", c.COR_TEXTO),
    ]
    for i, (rotulo, valor, cor_metrica) in enumerate(metricas):
        x = 144 + (i % 2) * 342
        y = 235 + (i // 2) * 82
        painel(tela, (x, y, 328, 70))
        texto(tela, fontes, rotulo, (x + 15, y + 12), SUAVE, "pequena")
        texto(tela, fontes, valor, (x + 15, y + 34), cor_metrica)
    rotulos = f'Classificações corretas da IA: {e["ia_acertos"]}/{e["ia_total"]}'
    rotulos += f' ({r["ia"]}%)' if e["ia_total"] else " (sem amostras)"
    texto(tela, fontes, rotulos, (480, 421), c.COR_ALERTA, centro=True)
    texto(tela, fontes, "O alerta ajuda. Observar antes de agir faz a diferença.",
          (480, 454), SUAVE, "pequena", True)
    if partida["aviso"].startswith("Recorde só"):
        texto(tela, fontes, partida["aviso"], (480, 481), c.COR_ALERTA, "pequena", True)
    texto(tela, fontes, "R / ENTER: novo turno    •    ESC: sair", (480, 526), centro=True)
    texto(tela, fontes, "Precisão = robôs atingidos / disparos. Decisões = hostis / robôs atingidos.",
          (480, 560), SUAVE, "pequena", True)


def desenhar(tela, partida, fontes, recorde):
    tela.fill(c.COR_FUNDO)
    desenhar_arena(tela, partida, fontes)
    desenhar_hud(tela, partida, fontes, recorde)
    if partida["estado"] == "menu":
        desenhar_menu(tela, fontes)
    elif partida["estado"] == "pausado":
        desenhar_pausa(tela, fontes)
    elif partida["estado"] in ("vitoria", "derrota"):
        desenhar_resultado(tela, partida, fontes, recorde)
