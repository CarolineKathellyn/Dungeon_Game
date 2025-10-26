# 🚀 Quick Start - Dungeon Explorer

## Início Rápido (2 minutos)

### 1. Instalar PgZero
```bash
pip install pgzero
```

### 2. Executar o jogo
```bash
python dungeon_game.py
```

**Pronto! O jogo deve abrir!** 🎮

---

## Se houver erro de som

Os sons já foram criados. Mas se houver erro, execute:

```bash
python create_placeholder_sounds.py
```

Depois execute o jogo novamente.

---

## Controles Básicos

- **Menu**: Use o mouse para clicar nos botões
- **Jogo**: Use setas ou WASD para mover
- **Voltar ao menu**: Pressione SPACE após game over/vitória

---

## O que fazer no jogo?

1. Clique em "Start Game"
2. Mova o círculo azul (você) com as setas
3. Evite círculos vermelhos (inimigos)
4. Colete círculos amarelos (moedas)
5. Chegue ao quadrado verde (saída)

**Você tem 3 vidas. Boa sorte!** 🍀

---

## Precisa de mais informações?

- **Documentação completa**: Leia [README.md](README.md)
- **Como testar**: Leia [TESTING_GUIDE.md](TESTING_GUIDE.md)
- **Verificar requisitos**: Leia [REQUIREMENTS_COMPLIANCE.md](REQUIREMENTS_COMPLIANCE.md)
- **Resumo do projeto**: Leia [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)

---

## Estrutura dos Arquivos

```
dungeon_game.py          ← O JOGO (execute este!)
create_placeholder_sounds.py
sounds/                  ← Sons do jogo
  ├── step.wav
  ├── coin.wav
  ├── hit.wav
  └── win.wav
music/                   ← Música de fundo
  └── background.ogg
```

---

## Troubleshooting

### "ModuleNotFoundError: No module named 'pgzero'"
→ Execute: `pip install pgzero`

### Janela não abre
→ Verifique se Python 3.6+ está instalado
→ Tente: `pgzrun dungeon_game.py`

### Sem som
→ Os sons placeholder são silenciosos (normal)
→ Para sons reais, visite https://sfxr.me/

---

**Divirta-se!** 🎮✨
