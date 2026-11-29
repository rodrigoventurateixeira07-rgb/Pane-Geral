# Testes

Na raiz do projeto, com Pygame instalado:

```powershell
python -m unittest discover -s tests -v
```

São 44 casos. Os testes gráficos usam vídeo e áudio virtuais e não abrem uma janela interativa. Os arquivos temporários de recorde ficam isolados; o recorde pessoal não é alterado. A suíte também funciona com `python -m pytest -q` após instalar `requirements-dev.txt`.

Veja `docs/testes.md` para cobertura, limites da verificação e roteiro manual.
