import pygame
from pygame.math import Vector2
import sys
import random
import math

# Constants
WIDTH, HEIGHT = 1000, 700
FPS = 60
GRAVITY = 0.8
JUMP_STRENGTH = -18
ACCELERATION = 0.5
FRICTION = -0.12
BG_COLOR = (135, 206, 235)  # Sky blue background

# Colors for placeholders (replace with images later)
PLAYER_COLOR = (255, 215, 0)    # Yellow for cat (like WhatsApp emoji)
CAT_FACE_COLOR = (255, 255, 200) # Light yellow for face
PLATFORM_COLOR = (139, 69, 19)  # Brown for platforms
PIZZA_COLOR = (255, 0, 0)       # Red for pizza
DONUT_COLOR = (255, 215, 0)     # Yellow for donut
ENEMY_COLOR = (128, 0, 128)     # Purple for enemies
POWERUP_COLOR = (0, 255, 0)     # Green for power-ups
HEART_COLOR = (255, 0, 0)       # Red for hearts

# Game states
MENU = 0
PLAYING = 1
PAUSED = 2
GAME_OVER = 3
VICTORY = 4

# Particle system
class Particle:
    def __init__(self, x, y, color, velocity, life):
        self.x = x
        self.y = y
        self.color = color
        self.velocity = velocity
        self.life = life
        self.max_life = life
        self.size = random.randint(2, 6)
    
    def update(self):
        self.x += self.velocity[0]
        self.y += self.velocity[1]
        self.velocity[1] += 0.1  # gravity
        self.life -= 1
        return self.life > 0
    
    def draw(self, screen):
        alpha = int(255 * (self.life / self.max_life))
        color = (*self.color, alpha)
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)

class ParticleSystem:
    def __init__(self):
        self.particles = []
    
    def add_particles(self, x, y, color, count=10):
        for _ in range(count):
            velocity = [random.uniform(-3, 3), random.uniform(-5, -1)]
            life = random.randint(20, 40)
            self.particles.append(Particle(x, y, color, velocity, life))
    
    def update(self):
        self.particles = [p for p in self.particles if p.update()]
    
    def draw(self, screen):
        for particle in self.particles:
            particle.draw(screen)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.surf = pygame.Surface((50, 60), pygame.SRCALPHA)  # Larger for cat details
        self.rect = self.surf.get_rect()
        self.pos = Vector2(100, 500)
        self.vel = Vector2(0, 0)
        self.acc = Vector2(0, 0)
        self.on_ground = False
        self.score = 0
        self.health = 3
        self.max_health = 3
        self.invulnerable = 0
        self.double_jump = False
        self.speed_boost = 0
        self.animation_frame = 0
        self.facing_right = True
        self.draw_cat()

    def draw_cat(self):
        """Draw an anime-style cat sprite"""
        # Clear the surface
        self.surf.fill((0, 0, 0, 0))
        
        # Cat body (more rounded, anime style)
        pygame.draw.ellipse(self.surf, PLAYER_COLOR, (10, 35, 30, 25))
        
        # Cat head (larger, more anime-like)
        pygame.draw.circle(self.surf, CAT_FACE_COLOR, (25, 20), 16)
        
        # Cat ears (more pointed, anime style)
        pygame.draw.polygon(self.surf, PLAYER_COLOR, [(10, 6), (18, -2), (26, 6)])
        pygame.draw.polygon(self.surf, PLAYER_COLOR, [(24, 6), (32, -2), (40, 6)])
        
        # Inner ears (pink, anime style)
        pygame.draw.polygon(self.surf, (255, 182, 193), [(13, 5), (18, 0), (23, 5)])
        pygame.draw.polygon(self.surf, (255, 182, 193), [(27, 5), (32, 0), (37, 5)])
        
        # Eyes (big anime eyes)
        eye_color = (0, 0, 0) if self.invulnerable == 0 or (self.invulnerable // 10) % 2 == 0 else (255, 0, 0)
        # Left eye (big anime eye)
        pygame.draw.ellipse(self.surf, (255, 255, 255), (16, 10, 8, 10))  # White base
        pygame.draw.ellipse(self.surf, eye_color, (17, 12, 6, 6))  # Black pupil
        pygame.draw.circle(self.surf, (255, 255, 255), (19, 13), 2)  # Big highlight
        # Right eye (big anime eye)
        pygame.draw.ellipse(self.surf, (255, 255, 255), (26, 10, 8, 10))  # White base
        pygame.draw.ellipse(self.surf, eye_color, (27, 12, 6, 6))  # Black pupil
        pygame.draw.circle(self.surf, (255, 255, 255), (29, 13), 2)  # Big highlight
        
        # Nose (small, cute triangle)
        pygame.draw.polygon(self.surf, (255, 100, 100), [(23, 22), (27, 22), (25, 24)])
        
        # Mouth (anime style - small and cute)
        pygame.draw.arc(self.surf, (0, 0, 0), (20, 18, 10, 8), 0, 3.14, 1)
        
        # Cheek blush (anime style)
        pygame.draw.circle(self.surf, (255, 150, 150), (12, 25), 3)
        pygame.draw.circle(self.surf, (255, 150, 150), (38, 25), 3)
        
        # Whiskers (anime style - thinner)
        pygame.draw.line(self.surf, (0, 0, 0), (8, 20), (3, 18), 1)
        pygame.draw.line(self.surf, (0, 0, 0), (8, 22), (3, 20), 1)
        pygame.draw.line(self.surf, (0, 0, 0), (42, 20), (47, 18), 1)
        pygame.draw.line(self.surf, (0, 0, 0), (42, 22), (47, 20), 1)
        
        # Tail (anime style - more curved and fluffy)
        pygame.draw.arc(self.surf, PLAYER_COLOR, (-2, 25, 30, 35), 0, 1.57, 6)
        # Tail tip (fluffy)
        pygame.draw.circle(self.surf, PLAYER_COLOR, (22, 30), 4)
        
        # Legs (anime style - more rounded)
        pygame.draw.ellipse(self.surf, PLAYER_COLOR, (12, 55, 12, 15))
        pygame.draw.ellipse(self.surf, PLAYER_COLOR, (28, 55, 12, 15))
        
        # Paws (anime style - bigger and cuter)
        pygame.draw.circle(self.surf, (255, 255, 255), (18, 68), 4)
        pygame.draw.circle(self.surf, (255, 255, 255), (34, 68), 4)
        
        # Paw pads
        pygame.draw.circle(self.surf, (255, 200, 200), (18, 68), 2)
        pygame.draw.circle(self.surf, (255, 200, 200), (34, 68), 2)

    def update(self, platforms, collectibles, enemies, powerups, particles):
        self.acc = Vector2(0, GRAVITY)
        
        # Update invulnerability
        if self.invulnerable > 0:
            self.invulnerable -= 1
        
        # Update speed boost
        if self.speed_boost > 0:
            self.speed_boost -= 1
        
        # Horizontal movement
        keys = pygame.key.get_pressed()
        speed_multiplier = 1.5 if self.speed_boost > 0 else 1.0
        
        if keys[pygame.K_LEFT]:
            self.acc.x = -ACCELERATION * speed_multiplier
            self.facing_right = False
        if keys[pygame.K_RIGHT]:
            self.acc.x = ACCELERATION * speed_multiplier
            self.facing_right = True
        
        # Apply friction
        self.acc.x += self.vel.x * FRICTION
        # Equations of motion
        self.vel += self.acc
        self.pos += self.vel + 0.5 * self.acc
        
        # Wrap around screen edges (optional, or add walls)
        if self.pos.x > WIDTH:
            self.pos.x = 0
        if self.pos.x < 0:
            self.pos.x = WIDTH
        
        self.rect.midbottom = self.pos
        
        # Check collisions with platforms
        self.on_ground = False
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for hit in hits:
            if self.vel.y > 0:  # Falling down
                self.pos.y = hit.rect.top + 1
                self.vel.y = 0
                self.on_ground = True
                self.double_jump = True  # Reset double jump when landing
        
        # Collect items
        collected = pygame.sprite.spritecollide(self, collectibles, True)
        for item in collected:
            if item.type == "pizza":
                self.score += 10
                particles.add_particles(item.rect.centerx, item.rect.centery, PIZZA_COLOR)
            elif item.type == "donut":
                self.score += 20
                particles.add_particles(item.rect.centerx, item.rect.centery, DONUT_COLOR)
        
        # Collect power-ups
        powerup_collected = pygame.sprite.spritecollide(self, powerups, True)
        for powerup in powerup_collected:
            if powerup.type == "health":
                if self.health < self.max_health:
                    self.health += 1
                    particles.add_particles(powerup.rect.centerx, powerup.rect.centery, HEART_COLOR)
            elif powerup.type == "speed":
                self.speed_boost = 300  # 5 seconds at 60 FPS
                particles.add_particles(powerup.rect.centerx, powerup.rect.centery, POWERUP_COLOR)
            elif powerup.type == "double_jump":
                self.double_jump = True
                particles.add_particles(powerup.rect.centerx, powerup.rect.centery, (0, 0, 255))
        
        # Check enemy collisions
        if self.invulnerable == 0:
            enemy_hits = pygame.sprite.spritecollide(self, enemies, False)
            for enemy in enemy_hits:
                self.take_damage()
                particles.add_particles(self.rect.centerx, self.rect.centery, (255, 0, 0))
        
        # Animation
        self.animation_frame += 1

    def jump(self):
        if self.on_ground:
            self.vel.y = JUMP_STRENGTH
        elif self.double_jump:
            self.vel.y = JUMP_STRENGTH * 0.8  # Slightly weaker double jump
            self.double_jump = False
    
    def take_damage(self):
        if self.invulnerable == 0:
            self.health -= 1
            self.invulnerable = 120  # 2 seconds of invulnerability
            if self.health <= 0:
                return True  # Player died
        return False
    
    def draw_health(self, screen):
        for i in range(self.max_health):
            x = 10 + i * 30
            y = 10
            color = HEART_COLOR if i < self.health else (100, 100, 100)
            pygame.draw.circle(screen, color, (x, y), 10)
    
    def draw(self, screen):
        # Redraw cat with current state
        self.draw_cat()
        
        # Draw with invulnerability flash
        if self.invulnerable == 0 or (self.invulnerable // 10) % 2 == 0:
            # Add some visual flair based on animation
            if self.animation_frame % 20 < 10:
                # Slight size variation for "breathing" effect
                scale = 1.0 + 0.05 * math.sin(self.animation_frame * 0.2)
                scaled_surf = pygame.transform.scale(self.surf, 
                    (int(50 * scale), int(60 * scale)))
                screen.blit(scaled_surf, self.rect)
            else:
                screen.blit(self.surf, self.rect)

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height):
        super().__init__()
        self.surf = pygame.Surface((width, height))
        self.surf.fill(PLATFORM_COLOR)
        self.rect = self.surf.get_rect(topleft=(x, y))

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y, enemy_type="patrol"):
        super().__init__()
        self.enemy_type = enemy_type
        self.surf = pygame.Surface((30, 30))
        self.surf.fill(ENEMY_COLOR)
        self.rect = self.surf.get_rect(center=(x, y))
        self.pos = Vector2(x, y)
        self.vel = Vector2(0, 0)
        self.acc = Vector2(0, GRAVITY)
        self.direction = 1
        self.patrol_distance = 100
        self.start_x = x
        self.animation_frame = 0
        
    def update(self, platforms):
        self.acc = Vector2(0, GRAVITY)
        
        if self.enemy_type == "patrol":
            # Simple patrol behavior
            self.acc.x = self.direction * 0.3
            
            # Check if we've gone too far
            if abs(self.pos.x - self.start_x) > self.patrol_distance:
                self.direction *= -1
            
        elif self.enemy_type == "bouncer":
            # Bouncing enemy
            self.acc.x = self.direction * 0.5
            if self.pos.x < 0 or self.pos.x > WIDTH:
                self.direction *= -1
        
        # Apply physics
        self.vel += self.acc
        self.pos += self.vel + 0.5 * self.acc
        
        # Platform collision
        self.rect.midbottom = self.pos
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for hit in hits:
            if self.vel.y > 0:
                self.pos.y = hit.rect.top + 1
                self.vel.y = 0
        
        self.animation_frame += 1
    
    def draw(self, screen):
        # Add some visual effects
        if self.enemy_type == "bouncer":
            # Pulsing effect
            scale = 1.0 + 0.1 * math.sin(self.animation_frame * 0.3)
            scaled_surf = pygame.transform.scale(self.surf, 
                (int(30 * scale), int(30 * scale)))
            screen.blit(scaled_surf, self.rect)
        else:
            screen.blit(self.surf, self.rect)

class PowerUp(pygame.sprite.Sprite):
    def __init__(self, x, y, powerup_type):
        super().__init__()
        self.type = powerup_type
        self.surf = pygame.Surface((25, 25), pygame.SRCALPHA)
        self.rect = self.surf.get_rect(center=(x, y))
        self.animation_frame = 0
        
        # Draw different shapes for different power-ups
        if powerup_type == "health":
            pygame.draw.circle(self.surf, HEART_COLOR, (12, 12), 10)
        elif powerup_type == "speed":
            pygame.draw.rect(self.surf, POWERUP_COLOR, (5, 5, 15, 15))
        elif powerup_type == "double_jump":
            pygame.draw.polygon(self.surf, (0, 0, 255), 
                [(12, 5), (5, 20), (19, 20)])
    
    def update(self):
        self.animation_frame += 1
    
    def draw(self, screen):
        # Floating animation
        offset_y = 5 * math.sin(self.animation_frame * 0.1)
        draw_rect = self.rect.copy()
        draw_rect.y += offset_y
        screen.blit(self.surf, draw_rect)

class Collectible(pygame.sprite.Sprite):
    def __init__(self, x, y, type):
        super().__init__()
        self.type = type
        size = 35 if type == "pizza" else 25  # Pizza bigger than donut
        self.surf = pygame.Surface((size, size), pygame.SRCALPHA)
        self.rect = self.surf.get_rect(center=(x, y))
        self.animation_frame = 0
        self.draw_item()
    
    def draw_item(self):
        """Draw detailed pizza or donut"""
        size = self.surf.get_width()
        center = size // 2
        
        if self.type == "pizza":
            # Pizza base (crust)
            pygame.draw.circle(self.surf, (139, 69, 19), (center, center), center)
            
            # Pizza sauce (red)
            pygame.draw.circle(self.surf, (220, 20, 20), (center, center), center - 3)
            
            # Cheese (yellow)
            pygame.draw.circle(self.surf, (255, 215, 0), (center, center), center - 6)
            
            # Pepperoni slices
            pygame.draw.circle(self.surf, (180, 0, 0), (center - 8, center - 8), 3)
            pygame.draw.circle(self.surf, (180, 0, 0), (center + 8, center - 8), 3)
            pygame.draw.circle(self.surf, (180, 0, 0), (center - 8, center + 8), 3)
            pygame.draw.circle(self.surf, (180, 0, 0), (center + 8, center + 8), 3)
            pygame.draw.circle(self.surf, (180, 0, 0), (center, center), 3)
            
            # Green peppers
            pygame.draw.circle(self.surf, (0, 150, 0), (center - 5, center - 2), 2)
            pygame.draw.circle(self.surf, (0, 150, 0), (center + 5, center - 2), 2)
            pygame.draw.circle(self.surf, (0, 150, 0), (center - 5, center + 2), 2)
            pygame.draw.circle(self.surf, (0, 150, 0), (center + 5, center + 2), 2)
            
        else:  # Donut
            # Donut outer ring
            pygame.draw.circle(self.surf, DONUT_COLOR, (center, center), center, width=6)
            
            # Donut inner hole
            pygame.draw.circle(self.surf, (255, 255, 255), (center, center), center - 8)
            
            # Sprinkles
            sprinkle_colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 0, 255)]
            for i in range(8):
                angle = (i * 45) * math.pi / 180
                x = center + int((center - 4) * math.cos(angle))
                y = center + int((center - 4) * math.sin(angle))
                color = sprinkle_colors[i % len(sprinkle_colors)]
                pygame.draw.circle(self.surf, color, (x, y), 2)
    
    def update(self):
        self.animation_frame += 1
    
    def draw(self, screen):
        # Redraw item with current state
        self.draw_item()
        
        # Floating animation
        offset_y = 3 * math.sin(self.animation_frame * 0.15)
        draw_rect = self.rect.copy()
        draw_rect.y += offset_y
        screen.blit(self.surf, draw_rect)

# Initialize Pygame
pygame.init()
# Initialize audio mixer with specific parameters
pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=512)
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("A aventura do gatinho João")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 72)

# Load background music
music_loaded = False
music_file_path = "./juju17reaper.wav"

# Check if file exists first
import os
if os.path.exists(music_file_path):
    print(f"Arquivo de música encontrado: {music_file_path}")
    try:
        # Try to load the music file
        pygame.mixer.music.load(music_file_path)
        music_loaded = True
        print("Música carregada com sucesso!")
    except pygame.error as e:
        print(f"Erro ao carregar o arquivo de música: {e}")
        print("Tentando com diferentes parâmetros...")
        try:
            # Try with different audio settings
            pygame.mixer.quit()
            pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=1024)
            pygame.mixer.init()
            pygame.mixer.music.load(music_file_path)
            music_loaded = True
            print("Música carregada na segunda tentativa!")
        except Exception as e2:
            print(f"Erro na segunda tentativa: {e2}")
            print("Continuando sem música de fundo.")
else:
    print(f"Arquivo de música não encontrado: {music_file_path}")
    print("Verifique se o caminho está correto.")

# Game state
game_state = MENU
level = 1
max_level = 6

# Music control
music_playing = False

def start_music():
    """Start playing background music"""
    global music_playing
    if music_loaded and not music_playing:
        try:
            pygame.mixer.music.play(-1)  # -1 means loop forever
            pygame.mixer.music.set_volume(0.5)  # Set volume to 50%
            music_playing = True
            print("Música iniciada!")
        except pygame.error as e:
            print(f"Erro ao iniciar música: {e}")
    elif not music_loaded:
        print("Música não foi carregada. Não é possível reproduzir.")
        print("Verifique se o arquivo de música existe e está no formato correto.")

def stop_music():
    """Stop playing background music"""
    global music_playing
    if music_playing:
        try:
            pygame.mixer.music.stop()
            music_playing = False
            print("Música parada!")
        except pygame.error as e:
            print(f"Erro ao parar música: {e}")

def pause_music():
    """Pause background music"""
    if music_playing:
        try:
            pygame.mixer.music.pause()
            print("Música pausada!")
        except pygame.error as e:
            print(f"Erro ao pausar música: {e}")

def unpause_music():
    """Unpause background music"""
    if music_playing:
        try:
            pygame.mixer.music.unpause()
            print("Música retomada!")
        except pygame.error as e:
            print(f"Erro ao retomar música: {e}")

def create_level(level_num):
    """Create a level with platforms, collectibles, enemies, and power-ups"""
    platforms_list = [
        Platform(0, HEIGHT - 20, WIDTH, 20),  # Ground
    ]
    
    collectibles_list = []
    enemies_list = []
    powerups_list = []
    
    if level_num == 1:
        # Easy level
        platforms_list.extend([
            Platform(200, 500, 150, 20),
            Platform(400, 400, 100, 20),
            Platform(600, 300, 150, 20),
        ])
        collectibles_list = [
            Collectible(250, 450, "pizza"),
            Collectible(450, 350, "donut"),
            Collectible(650, 250, "pizza"),
        ]
        enemies_list = [
            Enemy(300, 450, "patrol"),
        ]
        powerups_list = [
            PowerUp(500, 350, "health"),
        ]
    
    elif level_num == 2:
        # Medium level
        platforms_list.extend([
            Platform(150, 550, 120, 20),
            Platform(300, 450, 100, 20),
            Platform(500, 350, 120, 20),
            Platform(700, 250, 100, 20),
            Platform(200, 200, 80, 20),
        ])
        collectibles_list = [
            Collectible(200, 500, "pizza"),
            Collectible(350, 400, "donut"),
            Collectible(550, 300, "pizza"),
            Collectible(750, 200, "donut"),
            Collectible(240, 150, "pizza"),
        ]
        enemies_list = [
            Enemy(200, 500, "patrol"),
            Enemy(550, 300, "bouncer"),
        ]
        powerups_list = [
            PowerUp(350, 400, "speed"),
            PowerUp(240, 150, "double_jump"),
        ]
    
    elif level_num == 3:
        # Hard level
        platforms_list.extend([
            Platform(100, 600, 100, 20),
            Platform(250, 500, 80, 20),
            Platform(400, 400, 100, 20),
            Platform(600, 300, 80, 20),
            Platform(750, 200, 100, 20),
            Platform(200, 150, 60, 20),
            Platform(500, 100, 60, 20),
        ])
        collectibles_list = [
            Collectible(150, 550, "pizza"),
            Collectible(290, 450, "donut"),
            Collectible(450, 350, "pizza"),
            Collectible(640, 250, "donut"),
            Collectible(800, 150, "pizza"),
            Collectible(230, 100, "donut"),
            Collectible(530, 50, "pizza"),
        ]
        enemies_list = [
            Enemy(150, 550, "patrol"),
            Enemy(450, 350, "bouncer"),
            Enemy(800, 150, "patrol"),
            Enemy(230, 100, "bouncer"),
        ]
        powerups_list = [
            PowerUp(290, 450, "health"),
            PowerUp(640, 250, "speed"),
            PowerUp(530, 50, "double_jump"),
        ]
    
    elif level_num == 4:
        # Very Hard level - Complex platforming
        platforms_list.extend([
            Platform(50, 650, 80, 20),
            Platform(200, 550, 60, 20),
            Platform(350, 450, 80, 20),
            Platform(500, 350, 60, 20),
            Platform(650, 250, 80, 20),
            Platform(800, 150, 60, 20),
            Platform(100, 100, 40, 20),
            Platform(300, 80, 40, 20),
            Platform(500, 60, 40, 20),
            Platform(700, 40, 40, 20),
            Platform(900, 20, 40, 20),
        ])
        collectibles_list = [
            Collectible(90, 600, "pizza"),
            Collectible(230, 500, "donut"),
            Collectible(390, 400, "pizza"),
            Collectible(530, 300, "donut"),
            Collectible(690, 200, "pizza"),
            Collectible(830, 100, "donut"),
            Collectible(120, 50, "pizza"),
            Collectible(320, 30, "donut"),
            Collectible(520, 10, "pizza"),
        ]
        enemies_list = [
            Enemy(90, 600, "patrol"),
            Enemy(390, 400, "bouncer"),
            Enemy(690, 200, "patrol"),
            Enemy(120, 50, "bouncer"),
            Enemy(520, 10, "patrol"),
        ]
        powerups_list = [
            PowerUp(230, 500, "health"),
            PowerUp(530, 300, "speed"),
            PowerUp(830, 100, "double_jump"),
            PowerUp(320, 30, "health"),
        ]
    
    elif level_num == 5:
        # Expert level - Balanced challenge
        platforms_list.extend([
            Platform(0, HEIGHT - 20, 120, 20),  # Ground
            Platform(150, 600, 80, 20),
            Platform(280, 500, 70, 20),
            Platform(400, 400, 80, 20),
            Platform(520, 300, 70, 20),
            Platform(640, 200, 80, 20),
            Platform(760, 100, 70, 20),
            Platform(880, 50, 80, 20),
            # Medium platforms for better flow
            Platform(200, 450, 50, 20),
            Platform(350, 350, 50, 20),
            Platform(500, 250, 50, 20),
            Platform(650, 150, 50, 20),
            Platform(800, 80, 50, 20),
        ])
        collectibles_list = [
            Collectible(190, 550, "pizza"),
            Collectible(315, 450, "donut"),
            Collectible(440, 350, "pizza"),
            Collectible(555, 250, "donut"),
            Collectible(680, 150, "pizza"),
            Collectible(795, 50, "donut"),
            Collectible(920, 10, "pizza"),
            Collectible(225, 400, "donut"),
            Collectible(375, 300, "pizza"),
            Collectible(525, 200, "donut"),
            Collectible(675, 100, "pizza"),
            Collectible(825, 30, "donut"),
        ]
        enemies_list = [
            Enemy(190, 550, "patrol"),
            Enemy(440, 350, "bouncer"),
            Enemy(680, 150, "patrol"),
            Enemy(920, 10, "bouncer"),
            Enemy(225, 400, "patrol"),
            Enemy(375, 300, "bouncer"),
            Enemy(525, 200, "patrol"),
            Enemy(675, 100, "bouncer"),
        ]
        powerups_list = [
            PowerUp(315, 450, "health"),
            PowerUp(555, 250, "speed"),
            PowerUp(795, 50, "double_jump"),
            PowerUp(825, 30, "health"),
        ]
    
    elif level_num == 6:
        # Master level - Final challenge
        platforms_list.extend([
            Platform(0, HEIGHT - 20, 80, 20),  # Ground
            Platform(120, 600, 50, 20),
            Platform(220, 500, 40, 20),
            Platform(320, 400, 50, 20),
            Platform(420, 300, 40, 20),
            Platform(520, 200, 50, 20),
            Platform(620, 100, 40, 20),
            Platform(720, 50, 50, 20),
            Platform(820, 20, 40, 20),
            Platform(920, 10, 50, 20),
            # Extra challenging platforms
            Platform(100, 450, 25, 20),
            Platform(200, 350, 25, 20),
            Platform(300, 250, 25, 20),
            Platform(400, 150, 25, 20),
            Platform(500, 100, 25, 20),
            Platform(600, 80, 25, 20),
            Platform(700, 60, 25, 20),
            Platform(800, 40, 25, 20),
            Platform(900, 30, 25, 20),
        ])
        collectibles_list = [
            Collectible(145, 550, "pizza"),
            Collectible(245, 450, "donut"),
            Collectible(345, 350, "pizza"),
            Collectible(445, 250, "donut"),
            Collectible(545, 150, "pizza"),
            Collectible(645, 50, "donut"),
            Collectible(745, 10, "pizza"),
            Collectible(845, 0, "donut"),
            Collectible(945, -10, "pizza"),
            Collectible(112, 400, "donut"),
            Collectible(212, 300, "pizza"),
            Collectible(312, 200, "donut"),
            Collectible(412, 100, "pizza"),
            Collectible(512, 50, "donut"),
            Collectible(612, 30, "pizza"),
            Collectible(712, 20, "donut"),
            Collectible(812, 10, "pizza"),
            Collectible(912, 0, "donut"),
        ]
        enemies_list = [
            Enemy(145, 550, "patrol"),
            Enemy(345, 350, "bouncer"),
            Enemy(545, 150, "patrol"),
            Enemy(745, 10, "bouncer"),
            Enemy(845, 0, "patrol"),
            Enemy(112, 400, "bouncer"),
            Enemy(312, 200, "patrol"),
            Enemy(512, 50, "bouncer"),
            Enemy(712, 20, "patrol"),
            Enemy(912, 0, "bouncer"),
        ]
        powerups_list = [
            PowerUp(245, 450, "health"),
            PowerUp(445, 250, "speed"),
            PowerUp(645, 50, "double_jump"),
            PowerUp(212, 300, "health"),
            PowerUp(412, 100, "speed"),
            PowerUp(612, 30, "double_jump"),
        ]
    
    return platforms_list, collectibles_list, enemies_list, powerups_list

def draw_menu():
    """Draw the main menu"""
    screen.fill(BG_COLOR)
    
    # Title
    title_text = big_font.render("A aventura do gatinho João", True, (0, 0, 0))
    title_rect = title_text.get_rect(center=(WIDTH//2, 150))
    screen.blit(title_text, title_rect)
    
    # Instructions
    instructions = [
        "Use as SETAS para se mover",
        "ESPAÇO para pular (pulo duplo disponível!)",
        "Colete pizzas e donuts para pontos",
        "Evite os inimigos roxos",
        "Colete power-ups para habilidades",
        "",
        "Pressione ESPAÇO para começar!",
        "M para música on/off"
    ]
    
    for i, instruction in enumerate(instructions):
        text = font.render(instruction, True, (0, 0, 0))
        text_rect = text.get_rect(center=(WIDTH//2, 250 + i * 40))
        screen.blit(text, text_rect)

def draw_game_over():
    """Draw game over screen"""
    screen.fill((50, 50, 50))
    
    game_over_text = big_font.render("FIM DE JOGO", True, (255, 0, 0))
    game_over_rect = game_over_text.get_rect(center=(WIDTH//2, 200))
    screen.blit(game_over_text, game_over_rect)
    
    score_text = font.render(f"Pontuação Final: {player.score}", True, (255, 255, 255))
    score_rect = score_text.get_rect(center=(WIDTH//2, 300))
    screen.blit(score_text, score_rect)
    
    restart_text = font.render("Pressione R para reiniciar ou ESC para o menu", True, (255, 255, 255))
    restart_rect = restart_text.get_rect(center=(WIDTH//2, 400))
    screen.blit(restart_text, restart_rect)

def draw_victory():
    """Draw victory screen"""
    screen.fill((0, 100, 0))
    
    # Show special message only for the last level
    if level >= max_level:
        victory_text = big_font.render("Feliz Aniversário, meu amor!", True, (255, 255, 0))
        victory_rect = victory_text.get_rect(center=(WIDTH//2, 200))
        screen.blit(victory_text, victory_rect)
    else:
        victory_text = big_font.render("VITÓRIA!", True, (255, 255, 0))
        victory_rect = victory_text.get_rect(center=(WIDTH//2, 200))
        screen.blit(victory_text, victory_rect)
    
    score_text = font.render(f"Pontuação Final: {player.score}", True, (255, 255, 255))
    score_rect = score_text.get_rect(center=(WIDTH//2, 300))
    screen.blit(score_text, score_rect)
    
    if level < max_level:
        next_text = font.render(f"Pressione ESPAÇO para o Nível {level + 1}", True, (255, 255, 255))
        next_rect = next_text.get_rect(center=(WIDTH//2, 400))
        screen.blit(next_text, next_rect)
    else:
        complete_text = font.render("Você completou todos os níveis!", True, (255, 255, 255))
        complete_rect = complete_text.get_rect(center=(WIDTH//2, 400))
        screen.blit(complete_text, complete_rect)
    
    menu_text = font.render("Pressione ESC para o menu", True, (255, 255, 255))
    menu_rect = menu_text.get_rect(center=(WIDTH//2, 450))
    screen.blit(menu_text, menu_rect)
    
    # Show music control in victory screen
    music_text = font.render("Pressione M para parar a música", True, (255, 255, 255))
    music_rect = music_text.get_rect(center=(WIDTH//2, 500))
    screen.blit(music_text, music_rect)

def reset_game():
    """Reset the game to initial state"""
    global all_sprites, platforms, collectibles, enemies, powerups, particles, player, level
    all_sprites = pygame.sprite.Group()
    platforms = pygame.sprite.Group()
    collectibles = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    powerups = pygame.sprite.Group()
    particles = ParticleSystem()
    
    player = Player()
    all_sprites.add(player)
    
    level = 1
    platforms_list, collectibles_list, enemies_list, powerups_list = create_level(level)
    
    for plat in platforms_list:
        all_sprites.add(plat)
        platforms.add(plat)
    
    for item in collectibles_list:
        all_sprites.add(item)
        collectibles.add(item)
    
    for enemy in enemies_list:
        all_sprites.add(enemy)
        enemies.add(enemy)
    
    for powerup in powerups_list:
        all_sprites.add(powerup)
        powerups.add(powerup)

# Initialize game
reset_game()

# Game loop
running = True
while running:
    clock.tick(FPS)
    
    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if game_state == MENU:
                if event.key == pygame.K_SPACE:
                    game_state = PLAYING
                    start_music()  # Start music when game begins
                elif event.key == pygame.K_m:
                    if music_playing:
                        stop_music()
                    else:
                        start_music()
            elif game_state == PLAYING:
                if event.key == pygame.K_SPACE:
                    player.jump()
                elif event.key == pygame.K_ESCAPE:
                    game_state = PAUSED
                    pause_music()  # Pause music when game is paused
                elif event.key == pygame.K_m:
                    if music_playing:
                        pause_music()
                    else:
                        unpause_music()
            elif game_state == PAUSED:
                if event.key == pygame.K_ESCAPE:
                    game_state = PLAYING
                    unpause_music()  # Resume music when game resumes
                elif event.key == pygame.K_m:
                    game_state = MENU
                    stop_music()  # Stop music when returning to menu
            elif game_state == GAME_OVER:
                if event.key == pygame.K_r:
                    reset_game()
                    game_state = PLAYING
                    start_music()  # Start music when restarting
                elif event.key == pygame.K_ESCAPE:
                    game_state = MENU
                    stop_music()  # Stop music when returning to menu
            elif game_state == VICTORY:
                if event.key == pygame.K_SPACE and level < max_level:
                    level += 1
                    platforms_list, collectibles_list, enemies_list, powerups_list = create_level(level)
                    
                    # Clear and recreate sprites
                    all_sprites.empty()
                    platforms.empty()
                    collectibles.empty()
                    enemies.empty()
                    powerups.empty()
                    
                    all_sprites.add(player)
                    for plat in platforms_list:
                        all_sprites.add(plat)
                        platforms.add(plat)
                    for item in collectibles_list:
                        all_sprites.add(item)
                        collectibles.add(item)
                    for enemy in enemies_list:
                        all_sprites.add(enemy)
                        enemies.add(enemy)
                    for powerup in powerups_list:
                        all_sprites.add(powerup)
                        powerups.add(powerup)
                    
                    game_state = PLAYING
                    # Music continues playing for next level
                elif event.key == pygame.K_ESCAPE:
                    game_state = MENU
                    stop_music()  # Stop music when returning to menu
                elif event.key == pygame.K_m:
                    # Toggle music in victory screen
                    if music_playing:
                        stop_music()
                    else:
                        start_music()
    
    # Update
    if game_state == PLAYING:
        # Update player
        player_died = player.update(platforms, collectibles, enemies, powerups, particles)
        if player_died:
            game_state = GAME_OVER
        
        # Update enemies
        for enemy in enemies:
            enemy.update(platforms)
        
        # Update collectibles and power-ups
        for item in collectibles:
            item.update()
        for powerup in powerups:
            powerup.update()
        
        # Update particles
        particles.update()
        
        # Check win condition
        if len(collectibles) == 0:
            game_state = VICTORY
            # Let music continue playing until the end when completing the final level
            # Music will only stop when returning to menu or restarting
    
    # Draw
    if game_state == MENU:
        draw_menu()
    elif game_state == PLAYING:
        screen.fill(BG_COLOR)
        
        # Draw all sprites
        for entity in all_sprites:
            if hasattr(entity, 'draw'):
                entity.draw(screen)
            else:
                screen.blit(entity.surf, entity.rect)
        
        # Draw particles
        particles.draw(screen)
        
        # Draw UI
        player.draw_health(screen)
        
        # Display score and level
        score_text = font.render(f"Pontuação: {player.score}", True, (0, 0, 0))
        screen.blit(score_text, (WIDTH - 150, 10))
        
        level_text = font.render(f"Nível: {level}", True, (0, 0, 0))
        screen.blit(level_text, (WIDTH - 150, 50))
        
        # Show controls
        controls_text = font.render("ESC: Pausar | M: Música", True, (0, 0, 0))
        screen.blit(controls_text, (10, HEIGHT - 30))
    
    elif game_state == PAUSED:
        screen.fill(BG_COLOR)
        
        # Draw game world
        for entity in all_sprites:
            if hasattr(entity, 'draw'):
                entity.draw(screen)
            else:
                screen.blit(entity.surf, entity.rect)
        
        particles.draw(screen)
        player.draw_health(screen)
        
        # Draw pause overlay
        overlay = pygame.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        screen.blit(overlay, (0, 0))
        
        pause_text = big_font.render("PAUSADO", True, (255, 255, 255))
        pause_rect = pause_text.get_rect(center=(WIDTH//2, HEIGHT//2 - 50))
        screen.blit(pause_text, pause_rect)
        
        resume_text = font.render("Pressione ESC para continuar ou M para o menu", True, (255, 255, 255))
        resume_rect = resume_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 20))
        screen.blit(resume_text, resume_rect)
        
        music_text = font.render("Pressione M para ligar/desligar a música", True, (255, 255, 255))
        music_rect = music_text.get_rect(center=(WIDTH//2, HEIGHT//2 + 60))
        screen.blit(music_text, music_rect)
    
    elif game_state == GAME_OVER:
        draw_game_over()
    
    elif game_state == VICTORY:
        draw_victory()
    
    pygame.display.flip()

pygame.quit()
sys.exit() 
