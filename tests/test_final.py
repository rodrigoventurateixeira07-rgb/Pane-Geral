"""Casos de borda, persistência, colisões e fluxo da versão final."""
import os
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
os.environ.setdefault("PYGAME_HIDE_SUPPORT_PROMPT", "1")

from collections import defaultdict
import copy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import pygame
from src import config as c
from src import jogo as j
from src import funcoes as f
from src.audio import carregar_sons, tocar_eventos
from src.dados import carregar_recorde, salvar_recorde
from src.visual import desenhar


class TestRegrasFinais(unittest.TestCase):
    def test_falso_positivo_no_limite(self):
        self.assertEqual(f.classificar_robo("inocente", 0.75, 0.75), "hostil")

    def test_inocente_corretamente_classificado(self):
        self.assertEqual(f.classificar_robo("inocente", 0.75, 0.1), "inocente")

    def test_pontos_podem_ficar_negativos(self):
        self.assertEqual(f.calcular_pontos(0, "inocente"), -10)

    def test_ultima_vida_tem_prioridade_no_fim_do_tempo(self):
        self.assertEqual(f.resultado_partida(0, 60), "derrota")

    def test_vitoria_no_limite(self):
        self.assertEqual(f.resultado_partida(1, 60), "vitoria")
        self.assertEqual(f.resultado_partida(1, 59.99), "jogando")

    def test_metricas_sem_amostras(self):
        self.assertEqual(f.resumir_desempenho(j.novo_jogo()["estatisticas"]),
                         {"precisao": 0, "decisoes": 0, "ia": 0})

    def test_metricas_com_denominadores_diferentes(self):
        e = {"disparos": 10, "hostis_atingidos": 3, "inocentes_atingidos": 1,
             "ia_acertos": 6, "ia_total": 8}
        self.assertEqual(f.resumir_desempenho(e), {"precisao": 40, "decisoes": 75, "ia": 75})


class TestRecorde(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.addCleanup(self.pasta.cleanup)
        self.caminho = Path(self.pasta.name) / "data" / "recorde.txt"

    def test_arquivo_ausente(self):
        self.assertEqual(carregar_recorde(self.caminho), 0)

    def test_cria_pasta_e_recupera_recorde(self):
        self.assertTrue(salvar_recorde(self.caminho, 80))
        self.assertEqual(carregar_recorde(self.caminho), 80)

    def test_nao_substitui_por_pontuacao_menor(self):
        salvar_recorde(self.caminho, 80)
        salvar_recorde(self.caminho, 10)
        self.assertEqual(carregar_recorde(self.caminho), 80)

    def test_texto_invalido_negativo_e_bytes_invalidos(self):
        self.caminho.parent.mkdir()
        for dados in (b"abc", b"", b"-10", b"\xff\xfe"):
            self.caminho.write_bytes(dados)
            self.assertEqual(carregar_recorde(self.caminho), 0)

    def test_falha_de_gravacao_nao_derruba_jogo(self):
        with patch.object(Path, "mkdir", side_effect=PermissionError):
            self.assertFalse(salvar_recorde(self.caminho, 20))


class TestPartida(unittest.TestCase):
    def setUp(self):
        self.p = j.novo_jogo()
        self.teclas = defaultdict(bool)

    def robo_no_jogador(self, tipo="hostil"):
        robo = j.criar_robo()
        robo["tipo"] = tipo
        robo["rect"] = self.p["jogador"].copy()
        robo["x"], robo["y"] = robo["rect"].topleft
        return robo

    def test_varios_hostis_so_causam_um_dano_durante_protecao(self):
        self.p["robos"] = [self.robo_no_jogador() for _ in range(3)]
        j.verificar_dano(self.p)
        j.verificar_dano(self.p)
        self.assertEqual(self.p["vidas"], 2)
        self.assertEqual(self.p["estatisticas"]["danos"], 1)
        self.p["protecao"] = 0
        j.verificar_dano(self.p)
        self.assertEqual(self.p["vidas"], 1)

    def test_inocente_nao_causa_dano(self):
        self.p["robos"] = [self.robo_no_jogador("inocente")]
        j.verificar_dano(self.p)
        self.assertEqual(self.p["vidas"], 3)

    def test_tiro_na_origem_nao_e_contado(self):
        j.disparar(self.p, self.p["jogador"].center)
        self.assertEqual(self.p["estatisticas"]["disparos"], 0)
        self.assertEqual(self.p["tiros"], [])

    def test_recarga_bloqueia_disparos_duplicados(self):
        j.disparar(self.p, (100, 200))
        j.disparar(self.p, (100, 200))
        self.assertEqual(self.p["estatisticas"]["disparos"], 1)

    def test_um_tiro_nao_atinge_dois_robos_sobrepostos(self):
        self.p["robos"] = [self.robo_no_jogador() for _ in range(2)]
        j.disparar(self.p, (100, 200))
        j.verificar_acertos(self.p)
        self.assertEqual(self.p["pontos"], 10)
        self.assertEqual(len(self.p["robos"]), 1)
        self.assertEqual(len(self.p["tiros"]), 0)

    def test_dois_tiros_nao_pontuam_duas_vezes_o_mesmo_robo(self):
        self.p["robos"] = [self.robo_no_jogador()]
        j.disparar(self.p, (100, 200))
        self.p["tiros"].append(copy.deepcopy(self.p["tiros"][0]))
        j.verificar_acertos(self.p)
        self.assertEqual(self.p["pontos"], 10)
        self.assertEqual(self.p["estatisticas"]["hostis_atingidos"], 1)

    def test_pontos_dependem_do_tipo_real_e_nao_do_rotulo(self):
        robo = self.robo_no_jogador("inocente")
        robo["classificacao"] = "hostil"
        self.p["robos"] = [robo]
        j.disparar(self.p, (100, 200))
        j.verificar_acertos(self.p)
        self.assertEqual(self.p["pontos"], -10)
        self.assertEqual(self.p["estatisticas"]["inocentes_atingidos"], 1)

    def test_tiro_fora_da_arena_e_removido(self):
        j.disparar(self.p, (100, 200))
        j.movimentar_tiros(self.p["tiros"], 10)
        self.assertEqual(self.p["tiros"], [])

    def test_pausa_congela_tempo_posicoes_e_disparos(self):
        self.p["estado"] = "pausado"
        antes = copy.deepcopy(self.p)
        j.atualizar_partida(self.p, 0.05, self.teclas)
        j.disparar(self.p, (100, 200))
        self.assertEqual(self.p, antes)

    def test_resultado_congela_tempo_e_placar(self):
        for estado in ("vitoria", "derrota"):
            self.p["estado"] = estado
            antes = copy.deepcopy(self.p)
            j.atualizar_partida(self.p, 0.05, self.teclas)
            self.assertEqual(self.p, antes)

    def test_movimento_diagonal_nao_e_mais_rapido(self):
        inicio = self.p["posicao"].copy()
        self.teclas[pygame.K_w] = True
        self.teclas[pygame.K_d] = True
        j.movimentar_jogador(self.p, self.teclas, 0.05)
        self.assertAlmostEqual(self.p["posicao"].distance_to(inicio), c.VELOCIDADE_JOGADOR * 0.05)

    def test_jogador_nao_entra_no_hud(self):
        self.teclas[pygame.K_w] = True
        j.movimentar_jogador(self.p, self.teclas, 10)
        self.assertEqual(self.p["jogador"].top, c.TOPO_ARENA)

    def test_robos_nascem_dentro_da_arena_e_longe_do_jogador(self):
        for _ in range(80):
            robo = j.criar_robo(self.p["jogador"])
            self.assertTrue(j.area_arena().contains(robo["rect"]))
            self.assertGreaterEqual(pygame.Vector2(robo["rect"].center).distance_to(self.p["jogador"].center), 180)

    def test_nascimento_contabiliza_classificacao(self):
        self.p["geracao"] = c.INTERVALO_ROBOS
        robo = j.criar_robo(self.p["jogador"])
        robo["classificacao"] = robo["tipo"]
        with patch.object(j, "criar_robo", return_value=robo):
            j.atualizar_partida(self.p, 0, self.teclas)
        self.assertEqual(self.p["estatisticas"]["ia_total"], 1)
        self.assertEqual(self.p["estatisticas"]["ia_acertos"], 1)

    def test_atualizacao_conclui_partida(self):
        self.p["decorrido"] = 59.99
        j.atualizar_partida(self.p, 0.02, self.teclas)
        self.assertEqual(self.p["estado"], "vitoria")
        self.assertEqual(self.p["decorrido"], 60)

    def test_atualizacao_perde_ultima_vida(self):
        self.p["vidas"] = 1
        self.p["robos"] = [self.robo_no_jogador()]
        j.atualizar_partida(self.p, 0, self.teclas)
        self.assertEqual(self.p["estado"], "derrota")

    def test_enter_inicia_e_r_reinicia_sem_estatisticas_antigas(self):
        evento = lambda tecla: pygame.event.Event(pygame.KEYDOWN, key=tecla)
        self.p = j.novo_jogo("menu")
        self.p, rodando = j.processar_evento(self.p, evento(pygame.K_RETURN))
        self.assertTrue(rodando)
        self.assertEqual(self.p["estado"], "jogando")
        self.p["estado"] = "derrota"
        self.p["pontos"] = 100
        self.p["estatisticas"]["disparos"] = 10
        self.p, _ = j.processar_evento(self.p, evento(pygame.K_r))
        self.assertEqual(self.p["pontos"], 0)
        self.assertEqual(self.p["estatisticas"]["disparos"], 0)
        self.assertEqual(self.p["vidas"], 3)

    def test_perder_foco_pausa_e_p_retorna(self):
        self.p, _ = j.processar_evento(self.p, pygame.event.Event(pygame.WINDOWFOCUSLOST))
        self.assertEqual(self.p["estado"], "pausado")
        self.p, _ = j.processar_evento(self.p, pygame.event.Event(pygame.KEYDOWN, key=pygame.K_p))
        self.assertEqual(self.p["estado"], "jogando")

    def test_esc_e_fechar_janela_encerram(self):
        for evento in (pygame.event.Event(pygame.QUIT), pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE)):
            self.assertFalse(j.processar_evento(self.p, evento)[1])


class TestIntegracao(unittest.TestCase):
    def setUp(self):
        pygame.init()
        self.addCleanup(pygame.quit)

    def test_todas_as_telas_renderizam(self):
        tela = pygame.display.set_mode((c.LARGURA_TELA, c.ALTURA_TELA))
        fontes = {nome: pygame.font.Font(None, tam) for nome, tam in
                  (("pequena", 19), ("normal", 25), ("media", 34), ("grande", 66))}
        for estado in ("menu", "jogando", "pausado", "vitoria", "derrota"):
            p = j.novo_jogo(estado)
            p["robos"] = [j.criar_robo() for _ in range(6)]
            desenhar(tela, p, fontes, 100)
            pygame.display.flip()

    def test_seis_efeitos_carregam(self):
        self.assertEqual(len(carregar_sons()), 6)

    def test_sem_dispositivo_de_audio(self):
        with patch("pygame.mixer.get_init", return_value=None), patch("pygame.mixer.init", side_effect=pygame.error):
            self.assertEqual(carregar_sons(), {})

    def test_sem_arquivos_de_audio(self):
        with patch("pygame.mixer.Sound", side_effect=FileNotFoundError):
            self.assertEqual(carregar_sons(), {})

    def test_mudo_descarta_eventos_pendentes(self):
        eventos = ["tiro", "acerto"]
        tocar_eventos({}, eventos, silenciado=True)
        self.assertEqual(eventos, [])

    def test_loop_principal_abre_e_fecha(self):
        with patch("pygame.event.get", return_value=[pygame.event.Event(pygame.QUIT)]):
            j.executar_jogo()
        self.assertFalse(pygame.get_init())
