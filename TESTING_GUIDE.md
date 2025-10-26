# Guia de Teste do Jogo

## Como Testar Todos os Requisitos

### 1. Instalação e Execução

```bash
# Instalar PgZero
pip install pgzero

# Criar sons placeholder
python create_placeholder_sounds.py

# Executar o jogo
python dungeon_game.py
```

---

## 2. Testes do Menu Principal

### ✅ Teste 1: Verificar Botões Clicáveis
1. Execute o jogo
2. Você deve ver 4 botões:
   - **Start Game**
   - **Sound: ON**
   - **Music: ON**
   - **Exit**
3. Passe o mouse sobre cada botão → deve mudar de cor (azul claro)
4. Clique em cada botão → deve executar a ação

### ✅ Teste 2: Toggle de Som
1. No menu, clique em "Sound: ON"
2. O texto deve mudar para "Sound: OFF"
3. Clique novamente → volta para "Sound: ON"
4. Estado persiste durante o jogo

### ✅ Teste 3: Toggle de Música
1. No menu, clique em "Music: ON"
2. O texto deve mudar para "Music: OFF"
3. A música de fundo deve parar
4. Clique novamente → música volta a tocar

### ✅ Teste 4: Botão Exit
1. Clique em "Exit"
2. O jogo deve fechar

---

## 3. Testes do Jogo Principal

### ✅ Teste 5: Iniciar Jogo
1. No menu, clique em "Start Game"
2. Deve carregar o jogo com:
   - Herói (círculo azul) na posição inicial
   - 4 inimigos (círculos vermelhos)
   - 8 moedas (círculos amarelos)
   - Paredes (blocos marrons)
   - Saída (quadrado verde)
   - UI mostrando: "Health: 3" e "Coins: 0"

### ✅ Teste 6: Movimento do Herói
1. Pressione setas ou WASD
2. O herói deve se mover **suavemente** entre células
3. Durante o movimento, você **não pode** mover novamente (espera chegar)
4. O herói **não** atravessa paredes
5. O herói **não** sai dos limites do mapa

### ✅ Teste 7: Animação do Herói (Idle)
1. Deixe o herói parado (não pressione nada)
2. Observe o círculo azul
3. Deve alternar entre duas tonalidades de azul
4. Isso simula animação de "respiração" ou "idle"

### ✅ Teste 8: Animação do Herói (Movimento)
1. Mova o herói com as setas
2. Durante o movimento, a animação continua
3. A frequência de mudança de frames é visível

### ✅ Teste 9: Movimento dos Inimigos
1. Observe os inimigos (círculos vermelhos)
2. Após alguns segundos, eles começam a se mover
3. Cada inimigo se move **suavemente** entre células
4. Eles se movem **automaticamente** (IA)

### ✅ Teste 10: Território dos Inimigos
1. Observe um inimigo específico
2. Marque mentalmente onde ele começou
3. Observe por 30-60 segundos
4. O inimigo deve ficar **próximo** à posição inicial
5. Não deve vagar para longe (raio de ~3 células)

### ✅ Teste 11: Animação dos Inimigos (Idle)
1. Observe um inimigo parado
2. Ele alterna entre duas tonalidades de vermelho
3. Isso é a animação idle do inimigo

### ✅ Teste 12: Animação dos Inimigos (Movimento)
1. Observe um inimigo se movendo
2. Durante o movimento, a animação continua
3. A animação é visualmente diferente de quando está parado

### ✅ Teste 13: Colisão com Inimigos
1. Mova o herói até colidir com um inimigo
2. Deve acontecer:
   - Som de "hit" (se som estiver ligado)
   - Vida diminui de 3 → 2
   - Herói retorna ao ponto inicial (canto superior esquerdo)
3. Repita até vida chegar a 0
4. Deve aparecer tela de "GAME OVER"

### ✅ Teste 14: Coleta de Moedas
1. Mova o herói sobre uma moeda (círculo amarelo)
2. Deve acontecer:
   - Som de "coin" (se som estiver ligado)
   - Moeda desaparece
   - Contador "Coins" aumenta
3. Colete todas as 8 moedas

### ✅ Teste 15: Condição de Vitória
1. Mova o herói até o quadrado verde (saída)
2. Quando o herói **chegar completamente** (não durante movimento):
   - Som de "win" (se som estiver ligado)
   - Tela de "VICTORY!"
   - Mostra quantas moedas foram coletadas

### ✅ Teste 16: Tela de Game Over
1. Perca toda a vida (colida 3 vezes com inimigos)
2. Aparece tela vermelha com "GAME OVER"
3. Pressione SPACE
4. Volta ao menu principal

### ✅ Teste 17: Tela de Vitória
1. Alcance a saída
2. Aparece tela verde com "VICTORY!"
3. Mostra número de moedas coletadas
4. Pressione SPACE
5. Volta ao menu principal

### ✅ Teste 18: Sons Durante o Jogo
1. Ligue o som no menu
2. Inicie o jogo
3. Mova o herói → som de passos
4. Colete moeda → som de moeda
5. Colida com inimigo → som de impacto
6. Alcance saída → som de vitória

### ✅ Teste 19: Toggle de Som Durante o Jogo
1. Inicie o jogo com som ligado
2. Volte ao menu (perca ou vença)
3. Desligue o som
4. Inicie novo jogo
5. Não deve haver sons de passo, moeda, etc.

### ✅ Teste 20: Geração Aleatória
1. Jogue uma partida
2. Volte ao menu e inicie outra
3. Posições de inimigos, moedas e paredes devem ser diferentes
4. Isso testa a aleatoriedade do mapa

---

## 4. Testes Técnicos (Código)

### ✅ Teste 21: Verificar Bibliotecas
Abra [dungeon_game.py](dungeon_game.py) e verifique as linhas 1-3:

```python
import pgzrun
import random
from pygame import Rect
```

✅ Apenas bibliotecas permitidas!

### ✅ Teste 22: Verificar Classes
Procure no código:

- Linha 21: `class AnimatedSprite:` ✅
- Linha 61: `class Player(AnimatedSprite):` ✅
- Linha 80: `class Enemy(AnimatedSprite):` ✅
- Linha 119: `class Button:` ✅

Todas são **classes originais** para movimento e animação!

### ✅ Teste 23: Verificar Animação de Sprites
Veja linhas 23-30 (sistema de frames):

```python
self.frames_idle = frames_idle      # Frames parado
self.frames_move = frames_move      # Frames movendo
self.frame_index = 0
self.frame_timer = 0
```

Linhas 31-36 (atualização de frames):
```python
def update_animation(self):
    self.frame_timer += 1
    if self.frame_timer >= 8:
        self.frame_index = (self.frame_index + 1) % len(self.current_frames)
```

✅ Sistema completo de animação por frames!

### ✅ Teste 24: Verificar IA dos Inimigos
Veja linhas 100-116 (método `ai_move`):

```python
def ai_move(self):
    # Calcula distância da posição inicial
    dist_from_home = abs(new_x - self.home_x) + abs(new_y - self.home_y)

    # Só se move dentro do território
    if dist_from_home <= self.patrol_range:
        possible_moves.append((dx, dy))
```

✅ IA que patrulha território específico!

### ✅ Teste 25: Verificar PEP8
Execute um linter (opcional):

```bash
pip install pycodestyle
pycodestyle dungeon_game.py
```

Ou verifique manualmente:
- ✅ Classes em PascalCase
- ✅ Funções em snake_case
- ✅ Constantes em UPPER_CASE
- ✅ Indentação de 4 espaços
- ✅ Nomes em inglês

---

## 5. Checklist Final

Marque cada item após testar:

### Requisitos Obrigatórios
- [ ] Jogo usa apenas pgzero, random, pygame.Rect
- [ ] É um roguelike (visão de cima, grid)
- [ ] Menu tem 4 botões clicáveis
- [ ] Toggle de som funciona
- [ ] Toggle de música funciona
- [ ] Tem música de fundo
- [ ] Tem 4 tipos de sons (passo, moeda, dano, vitória)
- [ ] Tem 4 inimigos
- [ ] Inimigos causam dano
- [ ] Inimigos patrulham território limitado
- [ ] Inimigos não saem da área
- [ ] Tem classes para movimento
- [ ] Tem classes para animação
- [ ] Herói tem animação idle (2+ frames)
- [ ] Herói tem animação movimento (2+ frames)
- [ ] Inimigos tem animação idle (2+ frames)
- [ ] Inimigos tem animação movimento (2+ frames)
- [ ] Movimento é suave entre células
- [ ] Código usa nomes em inglês
- [ ] Código segue PEP8
- [ ] Não há bugs evidentes
- [ ] Código é original

### Extras Implementados
- [x] Sistema de moedas colecionáveis
- [x] Sistema de vida (3 HP)
- [x] Tela de game over
- [x] Tela de vitória
- [x] Respawn ao tomar dano
- [x] Geração procedural de mapas
- [x] UI com informações do jogo
- [x] Feedback visual (botões hover)

---

## 6. Problemas Conhecidos e Soluções

### "ModuleNotFoundError: No module named 'pgzero'"
**Solução**: Execute `pip install pgzero`

### Sons não tocam
**Solução**: Os arquivos placeholder são silenciosos. Para ter sons reais:
1. Visite https://sfxr.me/
2. Crie sons simples
3. Salve como .wav na pasta sounds/
4. Substitua os arquivos existentes

### Música não toca
**Solução**: O placeholder de música é um arquivo vazio.
1. Baixe uma música .ogg
2. Substitua music/background.ogg
3. Ou use o toggle para desligar música

---

## 7. Conclusão

Se todos os testes passarem, o jogo está **100% conforme os requisitos**!

**Tempo estimado de teste completo**: 15-20 minutos

**Divirta-se testando o Dungeon Explorer!** 🎮
