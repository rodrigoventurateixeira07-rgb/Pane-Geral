"""Interface funcional da primeira etapa; acabamento vem na etapa 2."""
import math
import pygame
from src import config as c
from src.funcoes import resumir_desempenho


def desenhar(tela, partida, fontes, recorde):
    tela.fill(c.COR_FUNDO)
    fonte = fontes["normal"]
    for robo in partida["robos"]:
        pygame.draw.rect(tela, c.COR_HOSTIL if robo["tipo"] == "hostil" else c.COR_INOCENTE, robo["rect"])
        tela.blit(fontes["pequena"].render("IA: " + robo["classificacao"], True, c.COR_TEXTO),
                  (robo["rect"].x, robo["rect"].y - 18))
    pygame.draw.rect(tela, c.COR_JOGADOR, partida["jogador"])
    for tiro in partida["tiros"]:
        pygame.draw.circle(tela, c.COR_TIRO, tiro["rect"].center, 4)
    linhas = [f'Pontos: {partida["pontos"]}    Vidas: {partida["vidas"]}    '
              f'Tempo: {math.ceil(c.DURACAO_PARTIDA - partida["decorrido"])}    Recorde: {recorde}',
              "WASD/setas: mover | Clique: atirar | P: pausar | Esc: sair",
              "Vermelho: hostil (+10). Verde: inocente (-10). A IA pode errar."]
    for i, linha in enumerate(linhas):
        tela.blit(fonte.render(linha, True, c.COR_TEXTO), (20, 10 + 29 * i))
    if partida["estado"] != "jogando":
        pygame.draw.rect(tela, (35, 45, 55), (100, 190, 760, 300))
        textos = {"menu": ["PANE GERAL", "Sobreviva por 60 segundos. Observe antes de atirar.", "Enter: iniciar"],
                  "pausado": ["PAUSA", "P: continuar"],
                  "vitoria": ["TURNO CONCLUÍDO"], "derrota": ["PANE TOTAL"]}[partida["estado"]]
        if partida["estado"] in ("vitoria", "derrota"):
            e = partida["estatisticas"]
            resumo = resumir_desempenho(e)
            textos += [f'Pontos: {partida["pontos"]} | Hostis: {e["hostis_atingidos"]} | Inocentes: {e["inocentes_atingidos"]}',
                       f'Precisão: {resumo["precisao"]}% | Decisões: {resumo["decisoes"]}% | IA: {resumo["ia"]}%',
                       "R ou Enter: jogar novamente"]
        for i, linha in enumerate(textos):
            tela.blit(fonte.render(linha, True, c.COR_TEXTO), (125, 215 + i * 45))
