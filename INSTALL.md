# Instruções de Instalação

## Passo 1: Instalar PgZero

```bash
pip install pgzero
```

## Passo 2: Criar arquivos de som (opcional)

Execute o script helper para criar arquivos de som silenciosos:

```bash
python create_placeholder_sounds.py
```

Os arquivos já foram criados, mas você pode substituí-los por sons reais.

## Passo 3: Executar o jogo

```bash
python dungeon_game.py
```

Ou:

```bash
pgzrun dungeon_game.py
```

## Verificação dos Requisitos

O projeto usa **apenas**:
- ✅ pgzero
- ✅ random
- ✅ pygame.Rect (importação permitida)

**Nenhuma outra biblioteca** é usada!

## Estrutura Final

```
ProjetoPy/
├── dungeon_game.py              # Jogo principal (~400 linhas)
├── create_placeholder_sounds.py # Script helper para sons
├── README.md                    # Documentação completa
├── INSTALL.md                   # Este arquivo
├── sounds/
│   ├── step.wav
│   ├── coin.wav
│   ├── hit.wav
│   └── win.wav
└── music/
    └── background.ogg
```

## Para Testar

Após instalar o PgZero, execute:

```bash
python dungeon_game.py
```

Você verá o menu principal com 4 botões. Clique em "Start Game" para jogar!
