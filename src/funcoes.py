"""Regras testáveis sem abrir a janela do Pygame."""
import random


def limitar_valor(valor, minimo, maximo):
    return max(minimo, min(valor, maximo))


def classificar_robo(tipo_real, chance_acerto=0.75, sorteio=None):
    """Simula um classificador falível; não é aprendizado de máquina."""
    valor = random.random() if sorteio is None else sorteio
    if valor < chance_acerto:
        return tipo_real
    return "inocente" if tipo_real == "hostil" else "hostil"


def calcular_pontos(pontos, tipo_robo, premio=10, penalidade=10):
    """Permite pontuação negativa para penalizar disparos em inocentes."""
    return pontos + premio if tipo_robo == "hostil" else pontos - penalidade


def jogador_perdeu(vidas):
    return vidas <= 0


def tempo_restante(inicio_ms, agora_ms, duracao_segundos=60):
    """Função original mantida para os testes da entrega anterior."""
    decorrido = max(0, (agora_ms - inicio_ms) / 1000)
    return max(0, duracao_segundos - decorrido)


def percentual(parte, total):
    """Sem amostras, retorna zero em vez de dividir por zero."""
    return round(100 * parte / total) if total else 0


def resultado_partida(vidas, decorrido, duracao=60):
    """A perda da última vida tem prioridade no mesmo quadro do fim."""
    if jogador_perdeu(vidas):
        return "derrota"
    return "vitoria" if decorrido >= duracao else "jogando"


def resumir_desempenho(estatisticas):
    """Distingue precisão dos tiros, decisões do jogador e acerto da IA."""
    hostis = estatisticas["hostis_atingidos"]
    inocentes = estatisticas["inocentes_atingidos"]
    return {
        "precisao": percentual(hostis + inocentes, estatisticas["disparos"]),
        "decisoes": percentual(hostis, hostis + inocentes),
        "ia": percentual(estatisticas["ia_acertos"], estatisticas["ia_total"]),
    }
