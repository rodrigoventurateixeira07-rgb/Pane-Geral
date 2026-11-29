# Dados locais

O jogo lê e atualiza `recorde.txt`, em texto UTF-8. A ausência do arquivo é normal: será recriado ao concluir uma rodada com pontuação acima do recorde. Valores inválidos são tratados como zero. O arquivo está no `.gitignore` para não versionar o progresso pessoal.

`ranking.txt` foi herdado da base e não é carregado. Esta versão não implementa ranking de nomes.
