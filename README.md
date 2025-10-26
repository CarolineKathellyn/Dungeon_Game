# Dungeon Explorer - Roguelike Game ✨

Um jogo roguelike completo desenvolvido com PgZero seguindo todos os requisitos do projeto.

## Características

- **Gênero**: Roguelike com visão de cima
- **Menu Principal** com botões animados que respondem ao hover:
  - Começar o jogo
  - Toggle de som
  - Toggle de música
  - Sair
- **Animação de Sprites**: Personagens animados tanto parados quanto em movimento
- **Inimigos com IA**: 4 inimigos coloridos (vermelho, laranja, roxo, rosa) que patrulham seus territórios
- **Movimento Suave**: Transição animada entre células do grid
- **Sistema de Vida**: 3 pontos de vida com corações visuais
- **Coleta de Moedas**: 8 moedas animadas com bounce e rotação
- **Objetivo**: Chegar à saída (portal verde brilhante)


## Requisitos

- Python 3.6+
- PgZero (`pip install pgzero`)

## Estrutura do Projeto

```
ProjetoPy/
├── dungeon_game.py       # Arquivo principal do jogo
├── sounds/               # Pasta para efeitos sonoros
│   ├── step.wav         # Som de passo
│   ├── coin.wav         # Som de moeda
│   ├── hit.wav          # Som de dano
│   └── win.wav          # Som de vitória
├── music/                # Pasta para música de fundo
│   └── background.ogg   # Música de fundo
└── README.md            # Este arquivo
```

## Como Adicionar Sons

Como não posso criar arquivos de áudio reais, você precisa adicionar seus próprios arquivos:

1. **Sons (formato .wav)**:
   - `sounds/step.wav` - Som curto de passos
   - `sounds/coin.wav` - Som de moeda sendo coletada
   - `sounds/hit.wav` - Som de dano/impacto
   - `sounds/win.wav` - Som de vitória

2. **Música (formato .ogg ou .mp3)**:
   - `music/background.ogg` - Música de fundo do jogo

Você pode criar sons simples online em sites como:
- https://sfxr.me/ (para efeitos sonoros 8-bit)
- https://freesound.org/ (sons gratuitos)

## Como Executar

```bash
python dungeon_game.py
```

Ou usando o comando pgzrun:
```bash
pgzrun dungeon_game.py
```

## Controles

- **Setas** ou **WASD**: Mover o jogador
- **Mouse**: Navegar no menu e clicar nos botões
- **SPACE**: Retornar ao menu (nas telas de game over/vitória)

## Mecânicas do Jogo

1. **Movimento**: O jogador move-se em um grid com animação suave entre células
2. **Inimigos**: Patrulham áreas específicas e causam dano ao colidir com o jogador
3. **Moedas**: Colete moedas para aumentar sua pontuação
4. **Vida**: Você tem 3 pontos de vida. Ao perder todos, é game over
5. **Vitória**: Alcance o quadrado verde (saída) para vencer

## Detalhes Técnicos

### Classes Implementadas

- **Particle**: Sistema de partículas com física e fade-out
- **AnimatedSprite**: Classe base para sprites animados com movimento suave
- **Player**: Herói controlado pelo jogador com animação idle e movimento
- **Enemy**: Inimigo com IA de patrulha e animação
- **Button**: Botão clicável para o menu com animação de hover

### Animação de Sprites

Cada personagem possui:
- **frames_idle**: Lista de frames para animação parada (2 frames)
- **frames_move**: Lista de frames para animação de movimento (4 frames)
- Sistema de frame_timer para controlar a velocidade da animação

### IA dos Inimigos

Os inimigos usam um algoritmo simples de patrulha:
- Cada inimigo tem uma posição "home" e um raio de patrulha
- Movem-se aleatoriamente dentro de seu território
- Evitam paredes e limites do mapa
- Causam dano ao colidir com o jogador
