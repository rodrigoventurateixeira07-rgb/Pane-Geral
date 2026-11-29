"""Gera os seis efeitos próprios em WAV; não precisa de bibliotecas extras."""
import math
from pathlib import Path
import struct
import wave

PASTA = Path(__file__).resolve().parent.parent / "assets" / "sons"


def criar_som(nome, notas, duracao_nota=0.09):
    taxa = 22050
    dados = bytearray()
    for frequencia in notas:
        amostras = int(taxa * duracao_nota)
        for i in range(amostras):
            tempo = i / taxa
            envelope = min(1, i / (taxa * 0.008)) * (1 - i / amostras) ** 2
            valor = int(16000 * envelope * math.sin(2 * math.pi * frequencia * tempo))
            dados.extend(struct.pack("<h", valor))
    PASTA.mkdir(parents=True, exist_ok=True)
    with wave.open(str(PASTA / (nome + ".wav")), "wb") as arquivo:
        arquivo.setnchannels(1)
        arquivo.setsampwidth(2)
        arquivo.setframerate(taxa)
        arquivo.writeframes(dados)


def main():
    for nome, notas in {"tiro": [1100, 650], "acerto": [660, 990],
                        "erro": [230, 150], "dano": [130, 90],
                        "vitoria": [523, 659, 784, 1047],
                        "derrota": [392, 294, 196, 98]}.items():
        criar_som(nome, notas)
    print("Seis efeitos gerados em assets/sons.")


if __name__ == "__main__":
    main()
