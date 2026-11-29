# Validação da entrega final

## Verificação automática realizada

Ambiente: Windows, Python 3.12.13, Pygame 2.6.1. Vídeo e áudio virtuais do SDL nas verificações automáticas.

```powershell
python -m unittest discover -s tests -v
```

Resultado registrado nesta revisão: **44 testes aprovados**. A alternativa `python -m pytest -q` usa a mesma suíte; instale `requirements-dev.txt` para utilizá-la.

| Grupo | Verificações |
| --- | --- |
| Regras | Pontos positivos e negativos, classificação correta e incorreta dos dois tipos, limites, cronômetro e encerramento |
| Indicadores | Precisão e decisões com denominadores diferentes, acerto da IA e ausência de amostras |
| Combate | Um tiro por robô, sem pontuação duplicada, penalidade pelo tipo real, recarga e descarte de tiro fora da arena |
| Movimento e dano | Diagonal normalizada, limite da arena, nascimento distante, contato inocente e proteção após dano |
| Estados | Menu, vitória, derrota, pausa, perda de foco, reinício e saída |
| Persistência | Pasta/arquivo ausentes, recorde maior preservado, arquivo inválido e falha de gravação |
| Integração | Desenho de todas as telas, carregamento dos seis sons, áudio ausente, mudo e abertura/fechamento do loop |

Também foi executada uma simulação interna de uma rodada, chamando as mesmas funções de movimento, disparo, colisão e tempo do jogo, com uma política automática de movimento e mira. A rodada chegou à vitória em **60 segundos de tempo simulado**, com 1.201 atualizações de 0,05 s. Isso verifica o ciclo completo; não representa uma sessão manual de 60 segundos nem um teste de desempenho em tempo real.

Menu, arena e resultado foram renderizados e inspecionados visualmente. Não foram verificados por escuta os alto-falantes físicos da máquina: os arquivos de áudio foram carregados pelo dispositivo virtual.

## Roteiro manual para o grupo antes de entregar

1. Abrir `python main.py` ou o inicializador, conferir o menu e iniciar com Enter.
2. Mover por WASD e setas; confirmar que o técnico não sai da arena ou passa sobre o HUD.
3. Acertar um hostil e um inocente; conferir +10 e −10.
4. Observar um rótulo incorreto e explicar a diferença entre tipo real e palpite.
5. Encostar em um hostil, conferir a perda de uma vida e o círculo de proteção.
6. Pausar com P, esperar e continuar; conferir que tempo e objetos não avançaram durante a pausa. Trocar de janela e conferir a pausa automática.
7. Ouvir os efeitos e alternar M; conferir a indicação de som no rodapé.
8. Perder as vidas; conferir derrota e resultado congelado. Reiniciar com R.
9. Sobreviver até zero; conferir vitória, resumo e recorde. Fechar e abrir para verificar persistência de uma rodada concluída.
10. Executar os testes e conferir que a cópia usada na entrega contém código, sons, documentação e requirements.

Os itens acima são um roteiro de demonstração e conferência no computador da apresentação, não uma declaração de que houve teste manual de todos eles.
