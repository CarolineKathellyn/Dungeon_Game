"""
Script para criar arquivos de som placeholder (silenciosos)
para que o jogo possa ser executado sem erros.

Execute este script uma vez para criar os arquivos de som vazios.
Depois, você pode substituí-los por sons reais.
"""

import wave
import struct
import os

def create_silent_wav(filename, duration=0.1):
    """Create a silent WAV file"""
    sample_rate = 44100
    num_samples = int(sample_rate * duration)

    os.makedirs(os.path.dirname(filename), exist_ok=True)

    with wave.open(filename, 'w') as wav_file:
        wav_file.setnchannels(1)  # Mono
        wav_file.setsampwidth(2)  # 16-bit
        wav_file.setframerate(sample_rate)

        for _ in range(num_samples):
            wav_file.writeframes(struct.pack('h', 0))

    print(f"Created: {filename}")

def create_silent_ogg(filename):
    """Create a placeholder file for OGG"""
    os.makedirs(os.path.dirname(filename), exist_ok=True)

    # Create empty file - PgZero might not play it but won't crash
    with open(filename, 'wb') as f:
        f.write(b'')

    print(f"Created placeholder: {filename}")
    print("NOTA: Substitua este arquivo por um arquivo OGG real para ter música!")

# Create sound effects
create_silent_wav('sounds/step.wav', 0.1)
create_silent_wav('sounds/coin.wav', 0.2)
create_silent_wav('sounds/hit.wav', 0.3)
create_silent_wav('sounds/win.wav', 0.5)

# Create music placeholder
create_silent_ogg('music/background.ogg')

print("\nArquivos de som placeholder criados!")
print("O jogo pode agora ser executado sem erros de som.")
print("\nPara ter sons reais:")
print("1. Visite https://sfxr.me/ ou https://freesound.org/")
print("2. Crie/baixe os sons necessários")
print("3. Substitua os arquivos na pasta sounds/")
print("4. Adicione um arquivo OGG real em music/background.ogg")
