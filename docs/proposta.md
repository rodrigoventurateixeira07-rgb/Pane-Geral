# Proposta final — Pane Geral

## Identificação

Disciplina: Introdução a Algoritmos/Programação. Entrega 3: versão final, com prazo informado de 29/11/2026. Apresentação e demonstração: semana de 30/11/2026, conforme dia e horário definidos pela equipe docente.

Integrantes: Rodrigo Ventura, Daniel Costa, Daniel Viana e Felipe Custodio.

## Conceito e objetivo

Arcade de ação e sobrevivência em uma fábrica automatizada, com visão superior. O jogador controla um técnico e deve sobreviver a 60 segundos de tempo ativo com pelo menos uma das três vidas. A pontuação recompensa neutralizar hostis e penaliza atingir manutenção inocente.

O nome Pane Geral reúne a pane da fábrica e a falha dos alertas automatizados. O objetivo acadêmico é aplicar funções, condicionais, laços, listas, dicionários, arquivos e testes em um ciclo completo de jogo.

## Integração verificável do tema

Tema: confiabilidade de decisões automatizadas e supervisão humana.

Cada robô recebe um tipo real e um rótulo gerado por `classificar_robo`. Com chance de acerto configurada em 0,75, a função mantém ou inverte o tipo. Isso representa erros de classificação, incluindo falso positivo (inocente marcado como ameaça) e falso negativo (hostil marcado como seguro).

O tipo real determina cor, símbolo, movimento, dano e pontuação. O rótulo é apenas uma informação de apoio. Assim, confiar cegamente no rótulo pode tirar pontos ou expor o jogador ao hostil. O resultado mostra o desempenho do jogador e a taxa real de acerto dos rótulos.

Trata-se de simulação probabilística de um classificador, sem treinamento, inferência de modelo ou serviços externos. A probabilidade configurada não garante exatamente 75% de acerto em cada rodada.

Para verificar na demonstração: observe um corpo verde com `IA: AMEAÇA` ou um corpo vermelho com `IA: SEGURO`, compare o comportamento e mostre a consequência de um disparo. Como os rótulos são aleatórios, um exemplo específico pode exigir outra rodada. Os testes determinísticos cobrem ambos os erros sem depender de sorte.

## Regras implementadas

1. Uma arena de 960 × 640, com HUD separado da área de movimento.
2. Movimento por WASD ou setas, limitado à arena; a diagonal tem a mesma velocidade total.
3. Mira pelo mouse e disparos por clique, com intervalo mínimo de 0,2 segundo.
4. Hostis vermelhos com X perseguem o técnico; acertá-los soma 10 pontos.
5. Inocentes verdes com + circulam; acertá-los desconta 10 pontos, permitindo placar negativo.
6. Colisão com hostil retira uma vida e remove esse robô. A proteção dura 1,2 segundo.
7. Robôs surgem nas bordas, afastados do jogador, a cada 1,4 segundo de tempo ativo.
8. O classificador acerta com probabilidade de 75% por robô.
9. Sobreviver aos 60 segundos vence; zerar vidas perde. Derrota tem prioridade no mesmo quadro.
10. P pausa; perder o foco da janela também pausa. Tempo e movimento ficam congelados.
11. R ou Enter reiniciam depois do resultado, zerando a rodada e preservando o recorde.
12. Esc ou o fechamento da janela encerram a aplicação.

## Desempenho e persistência

HUD: pontos, vidas, tempo, barra de progresso e recorde. Resultado: hostis neutralizados, inocentes atingidos, precisão de tiros, decisões corretas e classificações corretas da IA, além do tempo sobrevivido.

Precisão = total de robôs atingidos / disparos. Decisões corretas = hostis atingidos / total atingido. Acerto da IA = classificações corretas / total de robôs gerados. A interface informa a falta de amostras e não divide por zero.

Recorde em arquivo texto, atualizado no encerramento de rodadas concluídas. Arquivo ausente, vazio, negativo ou inválido não impede abrir o jogo. Erro de escrita mantém a pontuação na sessão e exibe aviso.

## Estrutura e recursos

Código organizado em entrada, configuração, regras, jogo, desenho, áudio e persistência. O estado da rodada usa dicionários e listas. Desenhos próprios utilizam primitivas do Pygame, e a fonte é a padrão da biblioteca. Seis sons são sintetizados pelo script entregue, sem download de assets.

Os testes incluem regras puras e integração com vídeo/áudio virtuais. Fontes, recursos herdados e auxílio de ferramentas estão registrados em [creditos.md](creditos.md).

## Evolução em relação à versão parcial

- Menu com objetivo, controles e legenda; pausa manual e automática.
- Proteção após dano e criação de robôs longe do jogador.
- Posições fracionárias do jogador, preservando a velocidade do movimento.
- Arena separada do HUD e rótulos legíveis nas bordas.
- Cor e símbolo para distinguir tipos; técnico com mira e proteção visível.
- Resumo final com métricas do jogador e do classificador.
- Efeitos sonoros, opção de silenciar e continuidade sem áudio.
- Recorde tolerante a falhas e sem gravação a cada novo ponto.
- Documentação final, inicializador para Windows e testes ampliados.

## Limites da versão

Uma arena e dois tipos de robô. Não há tiros dos inimigos, fases adicionais, itens de cura, cadastro, ranking de nomes ou multiplayer. O dano vem de contato com hostis. O visual usa desenhos geométricos próprios; não há animações ou sprites de terceiros. A atualização por quadro tem limite de 50 ms para evitar saltos em travamentos, podendo desacelerar o tempo ativo em máquinas muito lentas.
