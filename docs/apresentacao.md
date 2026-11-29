# Roteiro de apresentação — Pane Geral

Organizar entre os quatro integrantes conforme o tempo que a equipe docente conceder. Demonstração e apresentação previstas para a semana de 30/11/2026, em dia e horário definidos pela disciplina.

## 1. Problema e proposta

“O Pane Geral coloca o jogador em uma fábrica automatizada em pane. Para sobreviver por 60 segundos, ele precisa distinguir hostis de manutenção inocente. A classificação automatizada ajuda, mas pode errar.”

Mostrar o menu: objetivo, três vidas, cor/símbolo, controles e chance de acerto.

## 2. Demonstração das regras

Iniciar com Enter. Mover e atirar. Destacar o hostil vermelho com X e o inocente verde com +. Mostrar a consequência de acertar cada tipo. Pausar com P para explicar um rótulo errado, se houver; retomar para continuar.

A classificação é aleatória: não depender de aparecer um caso específico imediatamente. Caso seja necessário comprovar ambos os erros, mostrar `test_falso_positivo_no_limite` e os testes de `classificar_robo`.

## 3. Código e conteúdo de Algoritmos

- `main.py`: ponto de entrada.
- `src/jogo.py`: loop, eventos, estados, listas de tiros/robôs e dicionário da rodada.
- `src/funcoes.py`: condicionais, pontuação, classificação e porcentagens.
- `src/dados.py`: leitura, gravação e tratamento de exceções.
- `src/visual.py` e `src/audio.py`: separação entre regras e apresentação.

Explicar um caso concreto: um tiro toca um robô; o jogo consulta o tipo real, soma ou desconta pontos, incrementa a estatística e remove os objetos corretos. Um robô não pode pontuar duas vezes.

## 4. Resultado, tema e testes

Mostrar o resumo final ou os indicadores previstos. Distinguir precisão de tiro e decisão correta: atingir um inocente conta como acerto do projétil, mas é uma decisão ruim e tira pontos.

Explicar que a IA é simulada por probabilidade, e que a taxa observada pode mudar a cada rodada. O jogador tem informações para supervisionar os alertas.

Executar `python -m unittest discover -s tests -v` e mostrar o total de testes. Comentar um exemplo de colisão e um de pausa.

## Preparação

Instalar e testar o Pygame antes da aula. Levar a pasta completa, com `assets/sons`, e revisar quem explica cada módulo. Ensaiar uma rodada com mouse e teclado do equipamento usado na apresentação.

Perguntas que todos devem saber responder: por que o rótulo pode errar? O que determina os pontos? Como a pausa congela o tempo? Como um robô evita pontuar duas vezes? Onde o recorde é salvo? O que acontece sem som?
