# Pane Geral

Jogo arcade de sobrevivência com visão superior, desenvolvido em Python e Pygame para Introdução a Algoritmos/Programação. **Entrega 3 — versão final.**

## Integrantes

- Rodrigo Ventura
- Daniel Costa
- Daniel Viana
- Felipe Custodio

## Ideia e tema

Uma fábrica automatizada entrou em pane. Você controla um técnico que precisa sobreviver por **60 segundos**, distinguir robôs hostis de robôs de manutenção e decidir quando atirar. Os alertas do classificador podem estar errados: observar o corpo e o comportamento do robô evita decisões ruins.

O classificador é uma **simulação probabilística**, com 75% de chance de acerto por robô. Não utiliza aprendizado de máquina, API, internet ou dados pessoais. A taxa observada em uma rodada pode diferir de 75%. O tema aparece nos rótulos, nas penalidades e nas estatísticas finais.

## Executar

Ambiente validado: **Python 3.12.13 e Pygame 2.6.1 no Windows**. Precisa de teclado, mouse e espaço para uma janela de 960 × 640. A execução usa o interpretador Python.

Na pasta do projeto, onde está `main.py`:

```powershell
python -m pip install -r requirements.txt
python main.py
```

Se o Windows não reconhecer `python`, use `py -3.12` no lugar de `python`. Com Python e dependências instalados, também é possível abrir `iniciar_jogo.bat` com dois cliques. Ele procura primeiro `.venv`, depois Python 3.12 pelo launcher e, por último, `python` no PATH.

Instalação isolada opcional, sem precisar ativar o ambiente:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
```

A instalação inicial precisa baixar o Pygame; depois disso o jogo funciona offline. Erro `No module named pygame` indica que a dependência precisa ser instalada no mesmo Python usado para iniciar o jogo.

## Controles

| Tecla / ação | Função |
| --- | --- |
| Enter | Iniciar pelo menu ou jogar novamente no resultado |
| WASD ou setas | Movimentar o técnico |
| Mouse | Mirar |
| Clique esquerdo | Disparar; cada clique gera um tiro, com intervalo mínimo de 0,2 segundo |
| P | Pausar / continuar |
| M | Silenciar / reativar os efeitos sonoros |
| R | Jogar novamente depois da vitória ou derrota |
| Esc ou fechar a janela | Encerrar |

Ao perder o foco da janela, a partida pausa automaticamente. Use P para continuar.

## Regras e encerramento

- Você começa com **3 vidas**.
- **Hostil:** corpo vermelho com X; persegue o técnico; acertá-lo vale **+10 pontos**.
- **Manutenção inocente:** corpo verde com +; circula sem atacar; acertá-lo vale **−10 pontos**.
- O texto `IA: AMEAÇA` / `IA: SEGURO` é um palpite falível; o corpo representa o tipo real.
- Encostar em um hostil remove uma vida e esse robô. Há **1,2 segundo de proteção** antes de poder perder outra vida.
- A pontuação pode ficar negativa. Um tiro só atinge um robô e um robô só pontua uma vez.
- Sobreviver aos 60 segundos de tempo ativo vence a rodada. Perder todas as vidas causa derrota. Se ambos ocorrerem no mesmo quadro, a derrota tem prioridade.
- Menu, pausa e resultado não consomem tempo da rodada. Depois do encerramento, tempo e placar ficam congelados até reiniciar.

## Indicadores de desempenho

Durante o jogo: pontos, vidas, tempo restante, barra de tempo e recorde. No resultado:

| Indicador | Cálculo |
| --- | --- |
| Hostis neutralizados / inocentes atingidos | Contagem real de cada tipo atingido |
| Precisão dos tiros | Robôs atingidos ÷ disparos × 100 |
| Decisões corretas | Hostis atingidos ÷ total de robôs atingidos × 100 |
| Classificações corretas da IA | Rótulos corretos ÷ robôs gerados × 100 |

As porcentagens são arredondadas. Sem amostras, a interface informa a ausência de disparos, acertos ou classificações. A métrica de decisões se refere somente aos robôs atingidos: não mede todo o comportamento do jogador. A métrica da IA considera todos os robôs gerados na rodada.

## Recorde e áudio

O maior placar de uma **rodada concluída**, por vitória ou derrota, é salvo em `data/recorde.txt`. Fechar uma rodada em andamento não registra seu placar. O arquivo é recriado se estiver ausente; valores inválidos são tratados como zero. A escrita usa arquivo temporário. Sem permissão para salvar, o recorde permanece na sessão e há um aviso no resultado.

Seis efeitos próprios sinalizam tiro, acerto em hostil, erro em inocente, dano, vitória e derrota. A ausência de dispositivo de áudio ou de um efeito não impede jogar. A legenda inferior mostra o estado do som.

## Organização

| Arquivo / pasta | Responsabilidade |
| --- | --- |
| `main.py` | Ponto de entrada |
| `src/jogo.py` | Estados, eventos, movimento, tiros e colisões |
| `src/funcoes.py` | Regras e cálculos sem dependência gráfica |
| `src/config.py` | Valores de equilíbrio, cores e caminhos |
| `src/visual.py` | Menu, arena, HUD, pausa e resultado |
| `src/audio.py` | Carregamento e reprodução tolerante a falhas |
| `src/dados.py` | Leitura e gravação do recorde |
| `assets/sons/` | Efeitos WAV entregues com o jogo |
| `scripts/gerar_sons.py` | Regeneração reproduzível dos efeitos |
| `tests/` | Testes automáticos |
| `docs/` | Proposta final, validação, apresentação e créditos |

Os caminhos dos dados e sons são relativos à localização do projeto, independentemente da pasta em que o terminal foi aberto. O bitmap e o arquivo de ranking herdados do template não são carregados; esta versão usa desenhos próprios e somente recorde local.

## Testar

Com o Pygame instalado, não é necessário instalar outra biblioteca para os testes:

```powershell
python -m unittest discover -s tests -v
```

Alternativamente, mantendo a opção da entrega anterior:

```powershell
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

São **44 testes**, incluindo pontuação, erros da IA, indicadores, cronômetro, proteção, colisões, pausa, reinício, recorde, desenho de todas as telas e áudio indisponível. Os testes gráficos usam os drivers virtuais do SDL. Consulte [a validação e o roteiro manual](docs/testes.md).

## Documentação e fontes

- [Proposta atualizada](docs/proposta.md)
- [Créditos e recursos externos](docs/creditos.md)
- [Roteiro para apresentar e demonstrar](docs/apresentacao.md)

Escopo final: uma arena, dois tipos de robô, classificação simulada, um recorde e rodadas curtas. Sem ranking de jogadores, multiplayer ou modelo de IA treinado. Em travamentos superiores a 50 ms por quadro, a atualização é limitada para evitar saltos: o tempo de jogo pode avançar mais devagar que o relógio externo.
