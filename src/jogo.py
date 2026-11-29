"""Eventos, movimento, colisões e estados usando funções e dicionários."""
import random

import pygame

from src import config as c
from src import funcoes as f
from src.dados import carregar_recorde, salvar_recorde
from src.audio import carregar_sons, tocar_eventos
from src.visual import desenhar


def area_arena():
    return pygame.Rect(12, c.TOPO_ARENA, c.LARGURA_TELA - 24,
                       c.BASE_ARENA - c.TOPO_ARENA)


def criar_jogador():
    jogador = pygame.Rect(0, 0, c.TAMANHO_JOGADOR, c.TAMANHO_JOGADOR)
    jogador.center = area_arena().center
    return jogador


def novo_jogo(estado="jogando"):
    return {
        "jogador": criar_jogador(),
        "posicao": pygame.Vector2(criar_jogador().topleft),
        "robos": [], "tiros": [], "pontos": 0, "vidas": c.VIDAS_INICIAIS,
        "decorrido": 0.0, "geracao": 0.0, "recarga": 0.0, "protecao": 0.0,
        "estado": estado, "sons": [], "aviso": "", "aviso_tempo": 0.0,
        "estatisticas": {"disparos": 0, "hostis_atingidos": 0,
                         "inocentes_atingidos": 0, "ia_total": 0,
                         "ia_acertos": 0, "danos": 0},
    }


def movimentar_jogador(partida, teclas, delta):
    direcao = pygame.Vector2(
        int(bool(teclas[pygame.K_d] or teclas[pygame.K_RIGHT]))
        - int(bool(teclas[pygame.K_a] or teclas[pygame.K_LEFT])),
        int(bool(teclas[pygame.K_s] or teclas[pygame.K_DOWN]))
        - int(bool(teclas[pygame.K_w] or teclas[pygame.K_UP])),
    )
    if direcao.length_squared():
        partida["posicao"] += direcao.normalize() * c.VELOCIDADE_JOGADOR * delta
    area = area_arena()
    posicao = partida["posicao"]
    jogador = partida["jogador"]
    posicao.x = f.limitar_valor(posicao.x, area.left, area.right - jogador.width)
    posicao.y = f.limitar_valor(posicao.y, area.top, area.bottom - jogador.height)
    jogador.topleft = (round(posicao.x), round(posicao.y))


def criar_robo(jogador=None):
    """Escolhe uma borda longe do jogador para evitar dano no nascimento."""
    area = area_arena()
    for _ in range(12):
        x = random.randint(area.left, area.right - c.TAMANHO_ROBO)
        y = random.randint(area.top, area.bottom - c.TAMANHO_ROBO)
        lado = random.randrange(4)
        if lado == 0:
            x = area.left
        elif lado == 1:
            x = area.right - c.TAMANHO_ROBO
        elif lado == 2:
            y = area.top
        else:
            y = area.bottom - c.TAMANHO_ROBO
        rect = pygame.Rect(x, y, c.TAMANHO_ROBO, c.TAMANHO_ROBO)
        if jogador is None or pygame.Vector2(rect.center).distance_to(jogador.center) >= 180:
            break
    else:
        cantos = [(area.left, area.top), (area.right - c.TAMANHO_ROBO, area.top),
                  (area.left, area.bottom - c.TAMANHO_ROBO),
                  (area.right - c.TAMANHO_ROBO, area.bottom - c.TAMANHO_ROBO)]
        rect.topleft = max(cantos, key=lambda p: pygame.Vector2(p).distance_to(jogador.center))
    tipo = random.choice(("hostil", "hostil", "inocente"))
    direcao = pygame.Vector2(random.uniform(-1, 1), random.uniform(-1, 1))
    if not direcao.length_squared():
        direcao.x = 1
    return {"rect": rect, "x": float(rect.x), "y": float(rect.y), "tipo": tipo,
            "classificacao": f.classificar_robo(tipo, c.CHANCE_ACERTO_IA),
            "velocidade": random.randint(65, 100) if tipo == "hostil" else random.randint(35, 55),
            "direcao": direcao.normalize()}


def movimentar_robos(robos, jogador, delta):
    area = area_arena()
    for robo in robos:
        direcao = robo["direcao"]
        if robo["tipo"] == "hostil":
            direcao = pygame.Vector2(jogador.center) - pygame.Vector2(robo["rect"].center)
            if direcao.length_squared():
                direcao = direcao.normalize()
        robo["x"] += direcao.x * robo["velocidade"] * delta
        robo["y"] += direcao.y * robo["velocidade"] * delta
        max_x = area.right - robo["rect"].width
        max_y = area.bottom - robo["rect"].height
        if (robo["x"] < area.left and direcao.x < 0) or (robo["x"] > max_x and direcao.x > 0):
            robo["direcao"].x *= -1
        if (robo["y"] < area.top and direcao.y < 0) or (robo["y"] > max_y and direcao.y > 0):
            robo["direcao"].y *= -1
        robo["x"] = f.limitar_valor(robo["x"], area.left, max_x)
        robo["y"] = f.limitar_valor(robo["y"], area.top, max_y)
        robo["rect"].topleft = (round(robo["x"]), round(robo["y"]))


def criar_tiro(jogador, destino):
    origem = pygame.Vector2(jogador.center)
    direcao = pygame.Vector2(destino) - origem
    if not direcao.length_squared():
        return None
    rect = pygame.Rect(0, 0, 8, 8)
    rect.center = origem
    return {"posicao": origem, "velocidade": direcao.normalize() * c.VELOCIDADE_TIRO,
            "rect": rect}


def disparar(partida, destino):
    if partida["estado"] != "jogando" or partida["recarga"] > 0:
        return
    tiro = criar_tiro(partida["jogador"], destino)
    if tiro is not None:
        partida["tiros"].append(tiro)
        partida["estatisticas"]["disparos"] += 1
        partida["recarga"] = c.INTERVALO_TIRO
        partida["sons"].append("tiro")


def movimentar_tiros(tiros, delta):
    for tiro in tiros:
        tiro["posicao"] += tiro["velocidade"] * delta
        tiro["rect"].center = (round(tiro["posicao"].x), round(tiro["posicao"].y))
    tiros[:] = [tiro for tiro in tiros if area_arena().colliderect(tiro["rect"])]


def verificar_acertos(partida):
    """Um projétil atinge no máximo um robô, que só pontua uma vez."""
    removidos = set()
    tiros_restantes = []
    for tiro in partida["tiros"]:
        for indice, robo in enumerate(partida["robos"]):
            if indice not in removidos and tiro["rect"].colliderect(robo["rect"]):
                tipo = robo["tipo"]
                partida["pontos"] = f.calcular_pontos(partida["pontos"], tipo,
                                                     c.PONTOS_HOSTIL, c.PENALIDADE_INOCENTE)
                contador = "hostis_atingidos" if tipo == "hostil" else "inocentes_atingidos"
                partida["estatisticas"][contador] += 1
                partida["aviso"] = "+10 · Hostil neutralizado" if tipo == "hostil" else "-10 · Inocente atingido!"
                partida["aviso_tempo"] = 1.2
                partida["sons"].append("acerto" if tipo == "hostil" else "erro")
                removidos.add(indice)
                break
        else:
            tiros_restantes.append(tiro)
    partida["tiros"] = tiros_restantes
    partida["robos"] = [r for i, r in enumerate(partida["robos"]) if i not in removidos]


def verificar_dano(partida):
    if partida["protecao"] > 0:
        return
    for robo in partida["robos"]:
        if robo["tipo"] == "hostil" and partida["jogador"].colliderect(robo["rect"]):
            partida["robos"].remove(robo)
            partida["vidas"] = max(0, partida["vidas"] - 1)
            partida["protecao"] = c.PROTECAO_DANO
            partida["estatisticas"]["danos"] += 1
            partida["sons"].append("dano")
            return


def atualizar_partida(partida, delta, teclas):
    """Só o tempo ativo avança; resultados e pausa ficam congelados."""
    if partida["estado"] != "jogando":
        return
    delta = f.limitar_valor(delta, 0, 0.05)
    partida["decorrido"] = min(c.DURACAO_PARTIDA, partida["decorrido"] + delta)
    for nome in ("protecao", "recarga", "aviso_tempo"):
        partida[nome] = max(0, partida[nome] - delta)
    movimentar_jogador(partida, teclas, delta)
    partida["geracao"] += delta
    if partida["geracao"] >= c.INTERVALO_ROBOS:
        robo = criar_robo(partida["jogador"])
        partida["robos"].append(robo)
        partida["estatisticas"]["ia_total"] += 1
        partida["estatisticas"]["ia_acertos"] += int(robo["tipo"] == robo["classificacao"])
        partida["geracao"] -= c.INTERVALO_ROBOS
    movimentar_robos(partida["robos"], partida["jogador"], delta)
    movimentar_tiros(partida["tiros"], delta)
    verificar_acertos(partida)
    verificar_dano(partida)
    partida["estado"] = f.resultado_partida(partida["vidas"], partida["decorrido"], c.DURACAO_PARTIDA)
    if partida["estado"] != "jogando":
        partida["sons"].append(partida["estado"])


def processar_evento(partida, evento):
    """Retorna a partida e se a janela deve permanecer aberta."""
    if evento.type == pygame.QUIT:
        return partida, False
    if evento.type == pygame.KEYDOWN:
        if evento.key == pygame.K_ESCAPE:
            return partida, False
        if evento.key == pygame.K_RETURN and partida["estado"] in ("menu", "vitoria", "derrota"):
            return novo_jogo(), True
        if evento.key == pygame.K_r and partida["estado"] in ("vitoria", "derrota"):
            return novo_jogo(), True
        if evento.key == pygame.K_p:
            if partida["estado"] == "jogando":
                partida["estado"] = "pausado"
            elif partida["estado"] == "pausado":
                partida["estado"] = "jogando"
    if evento.type == pygame.WINDOWFOCUSLOST and partida["estado"] == "jogando":
        partida["estado"] = "pausado"
    if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
        disparar(partida, evento.pos)
    return partida, True


def executar_jogo():
    pygame.init()
    try:
        tela = pygame.display.set_mode((c.LARGURA_TELA, c.ALTURA_TELA))
        pygame.display.set_caption(c.TITULO_JOGO)
        relogio = pygame.time.Clock()
        fontes = {nome: pygame.font.Font(None, tamanho) for nome, tamanho in
                  (("pequena", 19), ("normal", 25), ("media", 34), ("grande", 66))}
        recorde = carregar_recorde(c.CAMINHO_RECORDE)
        sons = carregar_sons()
        silenciado = False
        partida = novo_jogo("menu")
        rodando = True
        while rodando:
            delta = relogio.tick(c.FPS) / 1000
            for evento in pygame.event.get():
                if evento.type == pygame.KEYDOWN and evento.key == pygame.K_m:
                    silenciado = not silenciado
                    if pygame.mixer.get_init():
                        pygame.mixer.stop()
                partida, continuar = processar_evento(partida, evento)
                rodando = rodando and continuar
            if not rodando:
                break
            anterior = partida["estado"]
            atualizar_partida(partida, delta, pygame.key.get_pressed())
            if anterior == "jogando" and partida["estado"] in ("vitoria", "derrota"):
                if partida["pontos"] > recorde:
                    recorde = partida["pontos"]
                    if not salvar_recorde(c.CAMINHO_RECORDE, recorde):
                        partida["aviso"] = "Recorde só nesta sessão: não foi possível salvar."
            tocar_eventos(sons, partida["sons"], silenciado)
            partida["som_status"] = "indisponível" if not sons else ("mudo" if silenciado else "ligado")
            desenhar(tela, partida, fontes, recorde)
            pygame.display.flip()
    finally:
        pygame.quit()
