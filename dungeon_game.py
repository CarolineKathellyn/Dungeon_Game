import pgzrun
import random
import math
from pygame import Rect

# Game constants
WIDTH = 800
HEIGHT = 600
TILE_SIZE = 64
GRID_WIDTH = WIDTH // TILE_SIZE
GRID_HEIGHT = HEIGHT // TILE_SIZE

# Game state
current_state = "menu"
sound_enabled = True
music_enabled = True
game_timer = 0


class Particle:
    """Visual particle effect"""

    def __init__(self, x, y, color, velocity_x=0, velocity_y=0, lifetime=30):
        self.x = x
        self.y = y
        self.color = color
        self.velocity_x = velocity_x
        self.velocity_y = velocity_y
        self.lifetime = lifetime
        self.max_lifetime = lifetime
        self.size = random.randint(3, 8)

    def update(self):
        """Update particle position and lifetime"""
        self.x += self.velocity_x
        self.y += self.velocity_y
        self.velocity_y += 0.2  # Gravity
        self.lifetime -= 1
        return self.lifetime > 0

    def draw(self):
        """Draw particle with fade out"""
        alpha = self.lifetime / self.max_lifetime
        size = int(self.size * alpha)
        if size > 0:
            screen.draw.filled_circle((int(self.x), int(self.y)), size, self.color)


class AnimatedSprite:
    """Base class for animated sprites with smooth movement"""

    def __init__(self, x, y, frames_idle, frames_move, speed=2):
        self.grid_x = x
        self.grid_y = y
        self.x = x * TILE_SIZE
        self.y = y * TILE_SIZE
        self.target_x = self.x
        self.target_y = self.y
        self.frames_idle = frames_idle
        self.frames_move = frames_move
        self.current_frames = frames_idle
        self.frame_index = 0
        self.frame_timer = 0
        self.speed = speed
        self.moving = False
        self.pulse = 0

    def update_animation(self):
        """Update sprite animation frames"""
        self.frame_timer += 1
        self.pulse += 0.1
        if self.frame_timer >= 8:
            self.frame_timer = 0
            self.frame_index = (self.frame_index + 1) % len(self.current_frames)

    def update_movement(self):
        """Smooth movement between grid cells"""
        if self.x < self.target_x:
            self.x = min(self.x + self.speed, self.target_x)
            self.moving = True
        elif self.x > self.target_x:
            self.x = max(self.x - self.speed, self.target_x)
            self.moving = True
        elif self.y < self.target_y:
            self.y = min(self.y + self.speed, self.target_y)
            self.moving = True
        elif self.y > self.target_y:
            self.y = max(self.y - self.speed, self.target_y)
            self.moving = True
        else:
            self.moving = False
            self.grid_x = self.target_x // TILE_SIZE
            self.grid_y = self.target_y // TILE_SIZE

        self.current_frames = self.frames_move if self.moving else self.frames_idle

    def move_to(self, grid_x, grid_y):
        """Set target position for smooth movement"""
        self.target_x = grid_x * TILE_SIZE
        self.target_y = grid_y * TILE_SIZE


class Player(AnimatedSprite):
    """Player character with animation"""

    def __init__(self, x, y):
        super().__init__(x, y, ["player_idle1", "player_idle2"],
                         ["player_walk1", "player_walk2", "player_walk3", "player_walk2"])
        self.health = 3
        self.coins = 0
        self.invincible_timer = 0

    def can_move(self, dx, dy):
        """Check if player can move to target position"""
        new_x = self.grid_x + dx
        new_y = self.grid_y + dy

        if new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            return False

        if (new_x, new_y) in walls:
            return False

        return True

    def try_move(self, dx, dy):
        """Attempt to move player"""
        if not self.moving and self.can_move(dx, dy):
            self.move_to(self.grid_x + dx, self.grid_y + dy)
            if sound_enabled:
                sounds.step.play()

    def update(self):
        """Update player state"""
        self.update_movement()
        self.update_animation()
        if self.invincible_timer > 0:
            self.invincible_timer -= 1


class Enemy(AnimatedSprite):
    """Enemy character with AI movement"""

    def __init__(self, x, y, patrol_range=3):
        super().__init__(x, y, ["enemy_idle1", "enemy_idle2"],
                         ["enemy_walk1", "enemy_walk2", "enemy_walk3", "enemy_walk2"])
        self.home_x = x
        self.home_y = y
        self.patrol_range = patrol_range
        self.move_timer = 0
        self.direction = random.choice([(0, 1), (0, -1), (1, 0), (-1, 0)])
        self.color_variant = random.choice([
            (255, 50, 80),
            (255, 100, 50),
            (200, 50, 150),
            (150, 50, 255)
        ])

    def update(self):
        """Update enemy AI and movement"""
        self.update_movement()
        self.update_animation()

        if not self.moving:
            self.move_timer += 1
            if self.move_timer >= 30:
                self.move_timer = 0
                self.ai_move()

    def ai_move(self):
        """Simple AI: patrol around home position"""
        possible_moves = []

        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            new_x = self.grid_x + dx
            new_y = self.grid_y + dy

            dist_from_home = abs(new_x - self.home_x) + abs(new_y - self.home_y)

            if (0 <= new_x < GRID_WIDTH and 0 <= new_y < GRID_HEIGHT and
                (new_x, new_y) not in walls and
                dist_from_home <= self.patrol_range):
                possible_moves.append((dx, dy))

        if possible_moves:
            dx, dy = random.choice(possible_moves)
            self.move_to(self.grid_x + dx, self.grid_y + dy)


class Button:
    """Clickable menu button with animation"""

    def __init__(self, x, y, width, height, text, action):
        self.rect = Rect(x, y, width, height)
        self.text = text
        self.action = action
        self.hovered = False
        self.scale = 1.0
        self.glow = 0

    def update(self, mouse_pos):
        """Update button hover state"""
        was_hovered = self.hovered
        self.hovered = self.rect.collidepoint(mouse_pos)

        # Smooth scaling animation
        if self.hovered:
            self.scale = min(self.scale + 0.05, 1.1)
            self.glow = min(self.glow + 5, 50)
        else:
            self.scale = max(self.scale - 0.05, 1.0)
            self.glow = max(self.glow - 5, 0)

    def draw(self):
        """Draw button with gradient and glow"""
        # Calculate scaled rect
        center_x = self.rect.centerx
        center_y = self.rect.centery
        scaled_width = int(self.rect.width * self.scale)
        scaled_height = int(self.rect.height * self.scale)
        scaled_rect = Rect(
            center_x - scaled_width // 2,
            center_y - scaled_height // 2,
            scaled_width,
            scaled_height
        )

        # Glow effect
        if self.glow > 0:
            glow_rect = Rect(
                scaled_rect.x - self.glow // 10,
                scaled_rect.y - self.glow // 10,
                scaled_rect.width + self.glow // 5,
                scaled_rect.height + self.glow // 5
            )
            screen.draw.filled_rect(glow_rect, (100, 150, 255, 100))

        # Button gradient (simulated with layers)
        color_top = (80, 140, 255) if self.hovered else (60, 100, 180)
        color_bottom = (40, 80, 200) if self.hovered else (30, 60, 140)

        screen.draw.filled_rect(scaled_rect, color_bottom)

        # Highlight at top
        highlight_rect = Rect(scaled_rect.x, scaled_rect.y, scaled_rect.width, scaled_rect.height // 3)
        screen.draw.filled_rect(highlight_rect, color_top)

        # Border
        screen.draw.rect(scaled_rect, (255, 255, 255), 2)

        # Text with shadow
        shadow_offset = 2
        screen.draw.text(
            self.text,
            center=(center_x + shadow_offset, center_y + shadow_offset),
            fontsize=30,
            color=(0, 0, 0, 128)
        )
        screen.draw.text(
            self.text,
            center=(center_x, center_y),
            fontsize=30,
            color="white"
        )


# Game objects
player = None
enemies = []
walls = set()
coins = set()
exit_pos = None
buttons = []
particles = []
coin_animations = {}


def init_game():
    """Initialize new game"""
    global player, enemies, walls, coins, exit_pos, current_state, particles, coin_animations, game_timer

    player = Player(1, 1)
    enemies = []
    walls = set()
    coins = set()
    particles = []
    coin_animations = {}
    game_timer = 0

    # Generate walls
    for x in range(GRID_WIDTH):
        walls.add((x, 0))
        walls.add((x, GRID_HEIGHT - 1))
    for y in range(GRID_HEIGHT):
        walls.add((0, y))
        walls.add((GRID_WIDTH - 1, y))

    # Add some random walls
    for _ in range(15):
        x, y = random.randint(2, GRID_WIDTH - 3), random.randint(2, GRID_HEIGHT - 3)
        if (x, y) != (1, 1):
            walls.add((x, y))

    # Create enemies
    for _ in range(4):
        x = random.randint(5, GRID_WIDTH - 2)
        y = random.randint(2, GRID_HEIGHT - 2)
        if (x, y) not in walls and (x, y) != (1, 1):
            enemies.append(Enemy(x, y))

    # Place coins with animations
    for _ in range(8):
        x = random.randint(1, GRID_WIDTH - 2)
        y = random.randint(1, GRID_HEIGHT - 2)
        if (x, y) not in walls and (x, y) != (1, 1):
            coins.add((x, y))
            coin_animations[(x, y)] = random.uniform(0, math.pi * 2)

    # Exit position
    exit_pos = (GRID_WIDTH - 2, GRID_HEIGHT - 2)

    current_state = "playing"

    if music_enabled:
        music.play("background")


def init_menu():
    """Initialize menu buttons"""
    global buttons

    def start_game():
        init_game()

    def toggle_sound():
        global sound_enabled
        sound_enabled = not sound_enabled
        buttons[1].text = f"Sound: {'ON' if sound_enabled else 'OFF'}"

    def toggle_music():
        global music_enabled
        music_enabled = not music_enabled
        buttons[2].text = f"Music: {'ON' if music_enabled else 'OFF'}"
        if music_enabled:
            music.play("background")
        else:
            music.stop()

    def quit_game():
        exit()

    buttons = [
        Button(WIDTH // 2 - 100, 200, 200, 50, "Start Game", start_game),
        Button(WIDTH // 2 - 100, 270, 200, 50, "Sound: ON", toggle_sound),
        Button(WIDTH // 2 - 100, 340, 200, 50, "Music: ON", toggle_music),
        Button(WIDTH // 2 - 100, 410, 200, 50, "Exit", quit_game)
    ]


def draw():
    """Main draw function"""
    screen.clear()

    if current_state == "menu":
        draw_menu()
    elif current_state == "playing":
        draw_game()
    elif current_state == "game_over":
        draw_game_over()
    elif current_state == "victory":
        draw_victory()


def draw_menu():
    """Draw main menu with animated background"""
    # Animated gradient background
    for i in range(20):
        offset = int(math.sin(game_timer * 0.02 + i * 0.2) * 20)
        color_value = 20 + i * 2
        screen.draw.filled_rect(
            Rect(0, i * 30 + offset, WIDTH, 30),
            (color_value, color_value, color_value + 40)
        )

    # Title with glow
    title_y = 80 + int(math.sin(game_timer * 0.05) * 10)

    # Glow layers
    for i in range(3, 0, -1):
        screen.draw.text(
            "DUNGEON EXPLORER",
            center=(WIDTH // 2, title_y),
            fontsize=50 + i * 2,
            color=(100, 150, 255, 80)
        )

    # Main title
    screen.draw.text(
        "DUNGEON EXPLORER",
        center=(WIDTH // 2, title_y),
        fontsize=50,
        color=(255, 255, 100)
    )

    # Subtitle
    screen.draw.text(
        "Collect coins and escape the dungeon!",
        center=(WIDTH // 2, title_y + 40),
        fontsize=20,
        color=(200, 200, 200)
    )

    for button in buttons:
        button.draw()


def draw_game():
    """Draw game screen with enhanced visuals"""
    # Dark gradient background
    for y in range(0, HEIGHT, 4):
        darkness = int(30 + (y / HEIGHT) * 30)
        screen.draw.filled_rect(Rect(0, y, WIDTH, 4), (darkness, darkness, darkness + 10))

    # Draw floor tiles with pattern
    for x in range(GRID_WIDTH):
        for y in range(GRID_HEIGHT):
            # Checkerboard pattern
            if (x + y) % 2 == 0:
                color = (45, 45, 50)
            else:
                color = (40, 40, 45)

            screen.draw.filled_rect(
                Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE),
                color
            )

            # Subtle grid lines
            screen.draw.rect(
                Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE),
                (60, 60, 70),
                1
            )

    # Draw walls with 3D effect
    for x, y in walls:
        wx, wy = x * TILE_SIZE, y * TILE_SIZE

        # Shadow
        screen.draw.filled_rect(
            Rect(wx + 4, wy + 4, TILE_SIZE, TILE_SIZE),
            (20, 20, 20)
        )

        # Main wall
        screen.draw.filled_rect(
            Rect(wx, wy, TILE_SIZE, TILE_SIZE),
            (100, 80, 60)
        )

        # Highlight
        screen.draw.filled_rect(
            Rect(wx, wy, TILE_SIZE, TILE_SIZE // 4),
            (130, 110, 90)
        )

        # Dark bottom
        screen.draw.filled_rect(
            Rect(wx, wy + TILE_SIZE * 3 // 4, TILE_SIZE, TILE_SIZE // 4),
            (70, 50, 40)
        )

        # Border
        screen.draw.rect(Rect(wx, wy, TILE_SIZE, TILE_SIZE), (80, 60, 40), 2)

    # Draw exit with glow and animation
    if exit_pos:
        ex, ey = exit_pos[0] * TILE_SIZE, exit_pos[1] * TILE_SIZE
        glow_pulse = int(math.sin(game_timer * 0.1) * 20 + 20)

        # Outer glow
        for i in range(4, 0, -1):
            screen.draw.rect(
                Rect(ex - i * 4, ey - i * 4, TILE_SIZE + i * 8, TILE_SIZE + i * 8),
                (0, 255 - i * 40, 0, 100),
                2
            )

        # Main exit
        screen.draw.filled_rect(
            Rect(ex, ey, TILE_SIZE, TILE_SIZE),
            (0, 200 + glow_pulse, 0)
        )

        # Sparkle effect
        for i in range(3):
            sparkle_offset = int(math.sin(game_timer * 0.15 + i) * 10)
            screen.draw.filled_circle(
                (ex + TILE_SIZE // 2 + sparkle_offset, ey + 10 + i * 20),
                3,
                (150, 255, 150)
            )

    # Draw coins with animation and glow
    for x, y in coins:
        cx = x * TILE_SIZE + TILE_SIZE // 2
        cy = y * TILE_SIZE + TILE_SIZE // 2

        # Update coin animation
        coin_animations[(x, y)] += 0.15
        bounce = int(math.sin(coin_animations[(x, y)]) * 5)
        rotation = coin_animations[(x, y)]

        # Outer glow
        for i in range(3, 0, -1):
            screen.draw.filled_circle(
                (cx, cy + bounce),
                12 + i * 3,
                (255, 215, 0, 50)
            )

        # Main coin with size variation (rotation effect)
        coin_size = int(8 + abs(math.sin(rotation)) * 4)
        screen.draw.filled_circle((cx, cy + bounce), coin_size, (255, 215, 0))

        # Highlight
        screen.draw.filled_circle((cx - 2, cy + bounce - 2), 3, (255, 255, 150))

        # Sparkle
        if int(rotation * 10) % 20 == 0:
            particles.append(
                Particle(cx, cy, (255, 255, 100),
                        random.uniform(-1, 1), random.uniform(-2, 0), 20)
            )

    # Draw enemies with glow and animation
    for enemy in enemies:
        ex = int(enemy.x + TILE_SIZE // 2)
        ey = int(enemy.y + TILE_SIZE // 2)

        # Pulse effect
        pulse = int(math.sin(enemy.pulse) * 3)

        # Shadow
        screen.draw.filled_circle((ex + 3, ey + 3), 24 + pulse, (0, 0, 0, 100))

        # Glow
        for i in range(2, 0, -1):
            screen.draw.filled_circle(
                (ex, ey),
                24 + pulse + i * 5,
                (*enemy.color_variant, 50)
            )

        # Main body
        color = enemy.color_variant if enemy.frame_index % 2 == 0 else tuple(max(c - 30, 0) for c in enemy.color_variant)
        screen.draw.filled_circle((ex, ey), 20 + pulse, color)

        # Eyes
        eye_offset = 6
        screen.draw.filled_circle((ex - eye_offset, ey - 4), 4, (255, 255, 255))
        screen.draw.filled_circle((ex + eye_offset, ey - 4), 4, (255, 255, 255))
        screen.draw.filled_circle((ex - eye_offset, ey - 4), 2, (0, 0, 0))
        screen.draw.filled_circle((ex + eye_offset, ey - 4), 2, (0, 0, 0))

    # Draw player with glow and effects
    px = int(player.x + TILE_SIZE // 2)
    py = int(player.y + TILE_SIZE // 2)

    # Pulse effect
    pulse = int(math.sin(player.pulse) * 3)

    # Invincibility flash
    if player.invincible_timer > 0 and player.invincible_timer % 10 < 5:
        return  # Skip drawing for flash effect

    # Shadow
    screen.draw.filled_circle((px + 3, py + 3), 26 + pulse, (0, 0, 0, 100))

    # Glow aura
    for i in range(3, 0, -1):
        screen.draw.filled_circle(
            (px, py),
            26 + pulse + i * 5,
            (100, 200, 255, 60)
        )

    # Main body
    color = (80, 180, 255) if player.frame_index % 2 == 0 else (60, 150, 230)
    screen.draw.filled_circle((px, py), 22 + pulse, color)

    # Highlight
    screen.draw.filled_circle((px - 6, py - 6), 6, (150, 220, 255))

    # Eyes
    eye_offset = 6
    screen.draw.filled_circle((px - eye_offset, py - 2), 3, (255, 255, 255))
    screen.draw.filled_circle((px + eye_offset, py - 2), 3, (255, 255, 255))
    screen.draw.filled_circle((px - eye_offset, py - 2), 1, (0, 0, 0))
    screen.draw.filled_circle((px + eye_offset, py - 2), 1, (0, 0, 0))

    # Draw particles
    for particle in particles:
        particle.draw()

    # Draw UI with style
    # Health bar
    health_x, health_y = 15, 15
    max_health = 3

    # Health background
    screen.draw.filled_rect(Rect(health_x - 5, health_y - 5, 150, 35), (20, 20, 30))
    screen.draw.rect(Rect(health_x - 5, health_y - 5, 150, 35), (100, 100, 120), 2)

    screen.draw.text("Health:", topleft=(health_x, health_y), fontsize=24, color=(200, 200, 200))

    for i in range(max_health):
        heart_x = health_x + 65 + i * 25
        if i < player.health:
            # Full heart
            screen.draw.filled_circle((heart_x, health_y + 10), 8, (255, 50, 80))
            screen.draw.filled_circle((heart_x - 3, health_y + 8), 4, (255, 100, 120))
            screen.draw.filled_circle((heart_x + 3, health_y + 8), 4, (255, 100, 120))
        else:
            # Empty heart
            screen.draw.circle((heart_x, health_y + 10), 8, (100, 100, 100))

    # Coins counter
    coin_x, coin_y = 15, 55
    screen.draw.filled_rect(Rect(coin_x - 5, coin_y - 5, 120, 35), (20, 20, 30))
    screen.draw.rect(Rect(coin_x - 5, coin_y - 5, 120, 35), (100, 100, 120), 2)

    screen.draw.text("Coins:", topleft=(coin_x, coin_y), fontsize=24, color=(200, 200, 200))
    screen.draw.filled_circle((coin_x + 70, coin_y + 12), 8, (255, 215, 0))
    screen.draw.text(f"{player.coins}", topleft=(coin_x + 85, coin_y), fontsize=24, color=(255, 255, 100))


def draw_game_over():
    """Draw game over screen with effects"""
    # Dark red gradient
    for y in range(0, HEIGHT, 4):
        red_value = int(80 + (y / HEIGHT) * 40)
        screen.draw.filled_rect(Rect(0, y, WIDTH, 4), (red_value, 0, 0))

    # Pulsing effect
    pulse = int(math.sin(game_timer * 0.1) * 20)

    # Title with shadow and glow
    for i in range(3, 0, -1):
        screen.draw.text(
            "GAME OVER",
            center=(WIDTH // 2 + 2, HEIGHT // 2 - 50 + 2),
            fontsize=60 + pulse + i * 2,
            color=(0, 0, 0, 100)
        )

    screen.draw.text(
        "GAME OVER",
        center=(WIDTH // 2, HEIGHT // 2 - 50),
        fontsize=60 + pulse,
        color=(255, 100, 100)
    )

    screen.draw.text(
        "Press SPACE to return to menu",
        center=(WIDTH // 2, HEIGHT // 2 + 50),
        fontsize=30,
        color=(200, 200, 200)
    )


def draw_victory():
    """Draw victory screen with celebration effects"""
    # Golden gradient
    for y in range(0, HEIGHT, 4):
        green_value = int(100 + (y / HEIGHT) * 100)
        screen.draw.filled_rect(Rect(0, y, WIDTH, 4), (0, green_value, 50))

    # Confetti particles
    if random.random() < 0.3:
        particles.append(
            Particle(
                random.randint(0, WIDTH),
                0,
                random.choice([(255, 215, 0), (255, 100, 200), (100, 200, 255)]),
                random.uniform(-2, 2),
                random.uniform(2, 5),
                100
            )
        )

    # Draw particles
    for particle in particles:
        particle.draw()

    # Pulsing effect
    pulse = int(math.sin(game_timer * 0.15) * 15)

    # Title with glow
    for i in range(3, 0, -1):
        screen.draw.text(
            "VICTORY!",
            center=(WIDTH // 2, HEIGHT // 2 - 80),
            fontsize=70 + pulse + i * 3,
            color=(255, 255, 0, 100)
        )

    screen.draw.text(
        "VICTORY!",
        center=(WIDTH // 2, HEIGHT // 2 - 80),
        fontsize=70 + pulse,
        color=(255, 255, 100)
    )

    # Stats with icons
    screen.draw.filled_circle((WIDTH // 2 - 80, HEIGHT // 2), 12, (255, 215, 0))
    screen.draw.text(
        f"Coins collected: {player.coins}",
        center=(WIDTH // 2, HEIGHT // 2 + 20),
        fontsize=30,
        color=(255, 255, 200)
    )

    screen.draw.text(
        "Press SPACE to return to menu",
        center=(WIDTH // 2, HEIGHT // 2 + 80),
        fontsize=25,
        color=(200, 200, 200)
    )


def update():
    """Main update function"""
    global current_state, game_timer, particles

    game_timer += 1

    # Update particles
    particles = [p for p in particles if p.update()]

    if current_state == "playing":
        player.update()

        # Update enemies
        for enemy in enemies:
            enemy.update()

        # Check player-enemy collision
        for enemy in enemies:
            if player.grid_x == enemy.grid_x and player.grid_y == enemy.grid_y and not player.moving:
                if player.invincible_timer == 0:
                    player.health -= 1
                    player.invincible_timer = 60

                    if sound_enabled:
                        sounds.hit.play()

                    # Damage particles
                    for _ in range(10):
                        particles.append(
                            Particle(
                                player.x + TILE_SIZE // 2,
                                player.y + TILE_SIZE // 2,
                                (255, 100, 100),
                                random.uniform(-3, 3),
                                random.uniform(-5, -2),
                                30
                            )
                        )

                    player.grid_x = 1
                    player.grid_y = 1
                    player.x = TILE_SIZE
                    player.y = TILE_SIZE
                    player.target_x = player.x
                    player.target_y = player.y

                    if player.health <= 0:
                        current_state = "game_over"
                        music.stop()

        # Check coin collection
        if (player.grid_x, player.grid_y) in coins:
            coins.remove((player.grid_x, player.grid_y))
            del coin_animations[(player.grid_x, player.grid_y)]
            player.coins += 1

            if sound_enabled:
                sounds.coin.play()

            # Coin collection particles
            for _ in range(15):
                particles.append(
                    Particle(
                        player.x + TILE_SIZE // 2,
                        player.y + TILE_SIZE // 2,
                        (255, 215, 0),
                        random.uniform(-4, 4),
                        random.uniform(-6, -2),
                        40
                    )
                )

        # Check exit
        if (player.grid_x, player.grid_y) == exit_pos and not player.moving:
            current_state = "victory"
            if sound_enabled:
                sounds.win.play()
            music.stop()


def on_key_down(key):
    """Handle keyboard input"""
    global current_state

    if current_state == "playing":
        if key == keys.UP or key == keys.W:
            player.try_move(0, -1)
        elif key == keys.DOWN or key == keys.S:
            player.try_move(0, 1)
        elif key == keys.LEFT or key == keys.A:
            player.try_move(-1, 0)
        elif key == keys.RIGHT or key == keys.D:
            player.try_move(1, 0)
    elif current_state in ["game_over", "victory"]:
        if key == keys.SPACE:
            current_state = "menu"


def on_mouse_move(pos):
    """Handle mouse movement"""
    if current_state == "menu":
        for button in buttons:
            button.update(pos)


def on_mouse_down(pos):
    """Handle mouse clicks"""
    if current_state == "menu":
        for button in buttons:
            if button.hovered:
                button.action()


# Initialize menu
init_menu()

pgzrun.go()
