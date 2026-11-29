# Créditos e referências

## Participação e apoio

Integrantes: Rodrigo Ventura, Daniel Costa, Daniel Viana e Felipe Custodio.

Base recebida: projeto local `Pane-Geral-parte-5`, derivado do template acadêmico `IntroAlgs_pygame_template-main`. O nome do template identifica a pasta fornecida; não foi inferido um endereço de repositório ou uma licença para ele.

Apoio de IA: ChatGPT/Codex auxiliou na revisão da base, nos ajustes de código, na elaboração de testes e na documentação desta versão final. Cabe ao grupo revisar, compreender e apresentar o que foi entregue, observando as orientações da disciplina.

## Recursos usados na execução

| Recurso | Origem / uso |
| --- | --- |
| Python | Linguagem e biblioteca padrão: arquivos, caminhos, aleatoriedade, testes e síntese WAV |
| Pygame 2.6.1 | Janela, eventos, teclado, mouse, relógio, colisões, desenho, fonte padrão e áudio |
| Fonte padrão do Pygame | `pygame.font.Font(None, tamanho)`; nenhum arquivo de fonte externo foi adicionado |
| Técnico, robôs, arena e interface | Desenhos construídos em `src/visual.py` com primitivas do Pygame |
| Seis efeitos WAV | Sintetizados por `scripts/gerar_sons.py`, que acompanha o projeto; sem samples externos |
| pytest, opcional | Executor alternativo de testes em desenvolvimento; não necessário para jogar ou usar unittest |

O `spritesheet.bmp` e `data/ranking.txt` herdados da base foram mantidos para preservar a estrutura recebida, mas **não são carregados nem usados** pelo jogo final. Não se atribui autoria ou licença própria a esses arquivos. A persistência ativa é somente `data/recorde.txt`.

## Referências técnicas consultadas

- [Documentação oficial do Pygame](https://www.pygame.org/docs/): loop, desenho, eventos, fonte e módulos da biblioteca.
- [unittest — documentação oficial do Python](https://docs.python.org/3/library/unittest.html): descoberta, asserções e organização dos testes.
- [wave — documentação oficial do Python](https://docs.python.org/3/library/wave.html): gravação dos efeitos em WAV PCM.

Licenças das ferramentas e bibliotecas permanecem as de seus respectivos distribuidores. Os links são referências técnicas; não há conexão de rede durante as rodadas.
