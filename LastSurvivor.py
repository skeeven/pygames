import pygame
import random
import math

pygame.init()

# Constants
WIDTH, HEIGHT = 1200, 700
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
DARK_RED = (139, 0, 0)
DARK_GREEN = (0, 100, 0)
GRAY = (128, 128, 128)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
CYAN = (0, 255, 255)


class Bullet:
    def __init__(self, x, y, damage):
        self.x = x
        self.y = y
        self.damage = damage
        self.speed = 12

        # Shoot straight up
        self.vx = 0
        self.vy = -self.speed

    def update(self):
        self.x += self.vx
        self.y += self.vy

    def is_off_screen(self):
        return self.x < 0 or self.x > WIDTH or self.y < 0 or self.y > HEIGHT

    def draw(self, screen):
        pygame.draw.circle(screen, YELLOW, (int(self.x), int(self.y)), 5)
        pygame.draw.circle(screen, ORANGE, (int(self.x), int(self.y)), 3)


class Zombie:
    def __init__(self, health_multiplier=1.0, speed_multiplier=1.0):
        # Spawn at top of right side
        self.x = random.randint(WIDTH // 2 + 50, WIDTH - 50)
        self.y = -30
        self.base_health = 1
        self.health = int(self.base_health * health_multiplier)
        self.max_health = self.health
        self.base_speed = 1.0
        self.speed = self.base_speed * speed_multiplier
        self.size = 20
        self.color = GREEN
        self.type = "normal"
        self.worth = 10

    def update(self, fan_active=False):
        # Apply fan slowdown if active
        if fan_active:
            self.y += self.speed * 0.3  # 70% slowdown from fan
        else:
            self.y += self.speed

    def take_damage(self, damage):
        self.health -= damage
        return self.health <= 0

    def draw(self, screen):
        # Zombie body
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size)

        # Eyes
        eye_offset = 6
        pygame.draw.circle(screen, RED, (int(self.x - eye_offset), int(self.y - 5)), 4)
        pygame.draw.circle(screen, RED, (int(self.x + eye_offset), int(self.y - 5)), 4)
        pygame.draw.circle(screen, BLACK, (int(self.x - eye_offset), int(self.y - 5)), 2)
        pygame.draw.circle(screen, BLACK, (int(self.x + eye_offset), int(self.y - 5)), 2)

        # Mouth
        pygame.draw.arc(screen, BLACK, (self.x - 8, self.y, 16, 10), 0, math.pi, 2)

        # Health bar for tank zombies
        if self.max_health > 1:
            bar_width = 50
            bar_height = 6
            health_ratio = self.health / self.max_health
            pygame.draw.rect(screen, RED, (self.x - bar_width // 2, self.y - self.size - 12, bar_width, bar_height))
            pygame.draw.rect(screen, GREEN,
                             (self.x - bar_width // 2, self.y - self.size - 12, bar_width * health_ratio, bar_height))


class TankZombie(Zombie):
    def __init__(self, health_multiplier=1.0, speed_multiplier=1.0):
        super().__init__(health_multiplier, speed_multiplier)
        self.base_health = 10
        self.health = int(self.base_health * health_multiplier)
        self.max_health = self.health
        self.base_speed = 1.0
        self.speed = self.base_speed * speed_multiplier
        self.size = 35
        self.color = DARK_RED
        self.type = "tank"
        self.worth = 100


class BossZombie(Zombie):
    def __init__(self, health_multiplier=1.0, speed_multiplier=1.0):
        super().__init__(health_multiplier, speed_multiplier)
        self.base_health = 500
        self.health = int(self.base_health * health_multiplier)
        self.max_health = self.health
        self.base_speed = 0.8
        self.speed = self.base_speed * speed_multiplier
        self.size = 50
        self.color = PURPLE
        self.type = "boss"
        self.worth = 1000


class PowerUp:
    def __init__(self, power_type):
        # Spawn at top of left side
        self.x = random.randint(50, WIDTH // 2 - 50)
        self.y = -30
        self.type = power_type
        self.speed = 2.0  # Consistent speed
        self.size = 25

        # For shooter powerups, track value
        self.shooter_value = 1 if power_type == "shooter" else 0

    def update(self):
        self.y += self.speed

    def is_off_screen(self):
        return self.y > HEIGHT + 50

    def draw(self, screen):
        # Pulsing effect
        pulse = math.sin(pygame.time.get_ticks() * 0.01) * 3
        current_size = self.size + pulse

        if self.type == "shooter":
            # Blue gun icon
            pygame.draw.circle(screen, BLUE, (int(self.x), int(self.y)), int(current_size))
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), int(current_size - 5))
            pygame.draw.rect(screen, BLACK, (self.x - 10, self.y - 4, 20, 8))

            # Show value
            font = pygame.font.Font(None, 20)
            text = font.render(f"+{self.shooter_value}", True, WHITE)
            screen.blit(text, (self.x - 10, self.y + 30))

        elif self.type == "damage":
            # Red damage boost icon
            pygame.draw.circle(screen, RED, (int(self.x), int(self.y)), int(current_size))
            pygame.draw.circle(screen, ORANGE, (int(self.x), int(self.y)), int(current_size - 8))
            # Lightning bolt effect
            points = [
                (self.x - 5, self.y - 10),
                (self.x + 2, self.y - 2),
                (self.x - 3, self.y),
                (self.x + 5, self.y + 10)
            ]
            pygame.draw.lines(screen, YELLOW, False, points, 3)

        elif self.type == "health":
            # Green health icon
            pygame.draw.circle(screen, GREEN, (int(self.x), int(self.y)), int(current_size))
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), int(current_size - 5))
            # Red cross
            pygame.draw.rect(screen, RED, (self.x - 12, self.y - 3, 24, 6))
            pygame.draw.rect(screen, RED, (self.x - 3, self.y - 12, 6, 24))

        elif self.type == "fan":
            # Cyan fan icon
            pygame.draw.circle(screen, CYAN, (int(self.x), int(self.y)), int(current_size))
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), int(current_size - 5))
            # Fan blades
            for angle in range(0, 360, 120):
                rad = math.radians(angle + pygame.time.get_ticks() * 0.5)
                end_x = self.x + math.cos(rad) * 12
                end_y = self.y + math.sin(rad) * 12
                pygame.draw.line(screen, BLUE, (self.x, self.y), (end_x, end_y), 3)


class Shooter:
    def __init__(self, x, y, is_player=False):
        self.x = x
        self.y = y
        self.is_player = is_player
        self.damage = 1
        self.fire_rate = 8 if is_player else 10  # Faster firing rate
        self.fire_timer = 0

    def update(self):
        self.fire_timer += 1

    def can_shoot(self):
        return self.fire_timer >= self.fire_rate

    def shoot(self):
        if self.can_shoot():
            self.fire_timer = 0
            return Bullet(self.x, self.y, self.damage)
        return None

    def auto_shoot(self):
        """Auto shoot straight forward"""
        return self.shoot()

    def draw(self, screen):
        if self.is_player:
            # Player character
            pygame.draw.circle(screen, BLUE, (int(self.x), int(self.y)), 25)
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y)), 20)
            pygame.draw.circle(screen, BLUE, (int(self.x), int(self.y)), 15)
            # Eyes
            pygame.draw.circle(screen, BLACK, (int(self.x - 6), int(self.y - 5)), 4)
            pygame.draw.circle(screen, BLACK, (int(self.x + 6), int(self.y - 5)), 4)
            # Gun pointing up
            pygame.draw.rect(screen, GRAY, (self.x - 5, self.y - 25, 10, 20))
        else:
            # Allied shooter
            pygame.draw.circle(screen, DARK_GREEN, (int(self.x), int(self.y)), 20)
            pygame.draw.circle(screen, GREEN, (int(self.x), int(self.y)), 15)
            # Gun pointing up
            pygame.draw.rect(screen, GRAY, (self.x - 4, self.y - 22, 8, 18))


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Zombie Last Survival")
        self.clock = pygame.time.Clock()
        self.running = True
        self.game_over = False

        # Game objects
        self.player = Shooter(WIDTH // 2, HEIGHT - 50, is_player=True)
        self.allied_shooters = []
        self.zombies = []
        self.bullets = []
        self.powerups = []

        # Game state
        self.health = 100
        self.max_health = 100
        self.score = 0
        self.wave = 1
        self.zombies_killed = 0
        self.normal_zombies_killed = 0  # Track for tank spawning
        self.shooter_powerup_value = 1  # Increases each time collected

        # Spawn timers
        self.zombie_spawn_timer = 0
        self.zombie_spawn_interval = 3  # Very fast spawning - 100 at a time
        self.zombies_in_current_batch = 0
        self.zombies_per_batch = 100
        self.completed_batches = 0  # Track completed batches

        self.powerup_spawn_timer = 0
        self.powerup_spawn_interval = 90  # More frequent powerups

        # Special zombie tracking
        self.boss_spawned_at_20 = False
        self.damage_25_wave_spawned = False
        self.last_special_wave_round = 0  # Track last special wave
        self.special_waves_completed = 0  # Track how many special waves beaten
        self.base_zombie_speed = 1.0  # Base speed that increases after waves

        # Fan effect
        self.fan_active = False
        self.fan_duration = 0
        self.fan_max_duration = 600  # 10 seconds

    def get_health_multiplier(self):
        """Calculate health multiplier based on completed special waves"""
        # Every 10 rounds increases health by 50%
        rounds_factor = (self.completed_batches // 10)
        # Additionally increase by 10% for each special wave completed
        special_wave_bonus = self.special_waves_completed * 0.1
        return 1.0 + (rounds_factor * 0.5) + special_wave_bonus

    def get_speed_multiplier(self):
        """Calculate speed multiplier based on completed special waves"""
        # Increase by 10% for each special wave completed
        return 1.0 + (self.special_waves_completed * 0.1)

    def spawn_zombie(self):
        """Spawn normal zombies in batches of 100"""
        health_mult = self.get_health_multiplier()
        speed_mult = self.get_speed_multiplier()
        self.zombies.append(Zombie(health_mult, speed_mult))
        self.zombies_in_current_batch += 1

    def spawn_tank_zombie(self):
        """Spawn a single tank zombie"""
        health_mult = self.get_health_multiplier()
        speed_mult = self.get_speed_multiplier()
        self.zombies.append(TankZombie(health_mult, speed_mult))

    def spawn_boss_zombie(self):
        """Spawn a level 3 boss zombie"""
        health_mult = self.get_health_multiplier()
        speed_mult = self.get_speed_multiplier()
        self.zombies.append(BossZombie(health_mult, speed_mult))

    def spawn_special_wave(self):
        """Spawn special wave every 10 rounds: 200 normal + 3 tanks + 1 boss"""
        health_mult = self.get_health_multiplier()
        speed_mult = self.get_speed_multiplier()

        # 200 normal zombies
        for _ in range(200):
            self.zombies.append(Zombie(health_mult, speed_mult))
        # 3 tank zombies
        for _ in range(3):
            self.zombies.append(TankZombie(health_mult, speed_mult))
        # 1 boss zombie
        self.zombies.append(BossZombie(health_mult, speed_mult))

        self.last_special_wave_round = self.completed_batches

    def spawn_massive_wave(self):
        """Spawn massive wave: 300 normal + 5 tanks + 1 boss"""
        health_mult = self.get_health_multiplier()
        speed_mult = self.get_speed_multiplier()

        # 300 normal zombies
        for _ in range(300):
            self.zombies.append(Zombie(health_mult, speed_mult))
        # 5 tank zombies
        for _ in range(5):
            self.zombies.append(TankZombie(health_mult, speed_mult))
        # 1 boss zombie
        self.zombies.append(BossZombie(health_mult, speed_mult))
        self.damage_25_wave_spawned = True

    def spawn_powerup(self):
        power_type = random.choice(["shooter", "damage", "health", "fan"])
        powerup = PowerUp(power_type)

        # Set shooter powerup value
        if power_type == "shooter":
            powerup.shooter_value = self.shooter_powerup_value

        self.powerups.append(powerup)

    def update(self):
        if self.game_over:
            return

        # Player movement - LEFT and RIGHT only at bottom
        keys = pygame.key.get_pressed()
        move_speed = 6

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.player.x = max(30, self.player.x - move_speed)
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.player.x = min(WIDTH - 30, self.player.x + move_speed)

        # Update player
        self.player.update()

        # Player auto-shoots straight forward
        bullet = self.player.auto_shoot()
        if bullet:
            self.bullets.append(bullet)

        # Update and position allied shooters
        for i, shooter in enumerate(self.allied_shooters):
            shooter.update()
            # Position shooters in a tighter formation (3x7 grid behind player)
            row = i // 3
            col = i % 3
            offset_x = (col - 1) * 40  # Tighter horizontal spacing
            offset_y = row * 35  # Tighter vertical spacing
            shooter.x = self.player.x + offset_x
            shooter.y = self.player.y + offset_y
            shooter.x = max(30, min(WIDTH - 30, shooter.x))
            shooter.y = max(HEIGHT - 300, min(HEIGHT - 50, shooter.y))

            # Allied shooters auto-shoot straight forward
            bullet = shooter.auto_shoot()
            if bullet:
                self.bullets.append(bullet)

        # Update bullets
        for bullet in self.bullets[:]:
            bullet.update()
            if bullet.is_off_screen():
                self.bullets.remove(bullet)

        # Update zombies
        for zombie in self.zombies[:]:
            zombie.update(self.fan_active)

            # Check if zombie reached the bottom
            if zombie.y > HEIGHT + 50:
                self.health -= 10
                self.zombies.remove(zombie)
                if self.health <= 0:
                    self.game_over = True

        # Update fan duration
        if self.fan_active:
            self.fan_duration -= 1
            if self.fan_duration <= 0:
                self.fan_active = False

        # Check bullet collisions with zombies
        for bullet in self.bullets[:]:
            hit = False
            for zombie in self.zombies[:]:
                dist = math.sqrt((bullet.x - zombie.x) ** 2 + (bullet.y - zombie.y) ** 2)
                if dist < zombie.size:
                    if zombie.take_damage(bullet.damage):
                        self.zombies.remove(zombie)
                        self.score += zombie.worth
                        self.zombies_killed += 1
                        if zombie.type == "normal":
                            self.normal_zombies_killed += 1
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    hit = True
                    break

            # Check bullet collisions with powerups
            if not hit:
                for powerup in self.powerups[:]:
                    dist = math.sqrt((bullet.x - powerup.x) ** 2 + (bullet.y - powerup.y) ** 2)
                    if dist < powerup.size:
                        self.collect_powerup(powerup)
                        self.powerups.remove(powerup)
                        if bullet in self.bullets:
                            self.bullets.remove(bullet)
                        break

        # Update powerups
        for powerup in self.powerups[:]:
            powerup.update()
            if powerup.is_off_screen():
                self.powerups.remove(powerup)

        # Spawn zombies in batches
        if self.zombies_in_current_batch < self.zombies_per_batch:
            self.zombie_spawn_timer += 1
            if self.zombie_spawn_timer >= self.zombie_spawn_interval:
                self.spawn_zombie()
                self.zombie_spawn_timer = 0
        else:
            # Batch complete, wait before starting next batch
            self.zombie_spawn_timer += 1
            if self.zombie_spawn_timer >= 180:  # 3 second delay between batches
                self.completed_batches += 1
                self.zombies_in_current_batch = 0
                self.zombie_spawn_timer = 0

                # Every 10 rounds, spawn special wave
                if self.completed_batches % 10 == 0 and self.completed_batches != self.last_special_wave_round:
                    self.spawn_special_wave()
                    # Check if all special wave zombies are defeated
                    # We'll track this by seeing if zombies drop below threshold after wave

        # Check if special wave is completed (when zombie count drops after wave)
        if self.last_special_wave_round == self.completed_batches and len(self.zombies) < 10:
            # Special wave cleared! Increase difficulty
            if self.last_special_wave_round > 0:  # Make sure it's not the first round
                self.special_waves_completed += 1
                self.last_special_wave_round = -1  # Prevent multiple triggers

        # Special spawn: Boss zombie when player has 20 allied shooters (one-time)
        if len(self.allied_shooters) >= 20 and not self.boss_spawned_at_20:
            multiplier = self.get_health_multiplier()
            self.zombies.append(BossZombie(multiplier))
            self.boss_spawned_at_20 = True

        # Special spawn: Massive wave when damage reaches 25 (one-time)
        if self.player.damage >= 25 and not self.damage_25_wave_spawned:
            self.spawn_massive_wave()

        # Spawn powerups continuously
        self.powerup_spawn_timer += 1
        if self.powerup_spawn_timer >= self.powerup_spawn_interval:
            self.spawn_powerup()
            self.powerup_spawn_timer = 0

    def collect_powerup(self, powerup):
        if powerup.type == "shooter":
            # Check if we've reached max shooters
            max_shooters = 20
            if len(self.allied_shooters) >= max_shooters:
                # At max, just give score bonus instead
                self.score += 50
                return

            # Add multiple allied shooters based on value, up to max
            shooters_to_add = min(powerup.shooter_value, max_shooters - len(self.allied_shooters))
            for _ in range(shooters_to_add):
                new_shooter = Shooter(self.player.x, self.player.y)
                new_shooter.damage = self.player.damage
                self.allied_shooters.append(new_shooter)

            # Increase value for next shooter powerup
            self.shooter_powerup_value += 1

        elif powerup.type == "damage":
            # Increase all shooters' damage
            self.player.damage += 1
            for shooter in self.allied_shooters:
                shooter.damage += 1

        elif powerup.type == "health":
            # Restore health
            self.health = min(self.max_health, self.health + 30)

        elif powerup.type == "fan":
            # Activate fan to slow zombies
            self.fan_active = True
            self.fan_duration = self.fan_max_duration

    def draw(self):
        # Background
        self.screen.fill((20, 20, 40))

        # Draw vertical divider
        pygame.draw.line(self.screen, (80, 80, 100), (WIDTH // 2, 0), (WIDTH // 2, HEIGHT), 3)

        # Draw spawn zones with labels
        font_small = pygame.font.Font(None, 28)

        # Left side - powerups zone (semi-transparent)
        left_surface = pygame.Surface((WIDTH // 2, HEIGHT))
        left_surface.set_alpha(30)
        left_surface.fill((0, 100, 200))
        self.screen.blit(left_surface, (0, 0))

        text = font_small.render("POWERUP ZONE", True, CYAN)
        self.screen.blit(text, (WIDTH // 4 - 80, 20))

        # Right side - zombie zone (semi-transparent)
        right_surface = pygame.Surface((WIDTH // 2, HEIGHT))
        right_surface.set_alpha(30)
        right_surface.fill((200, 0, 0))
        self.screen.blit(right_surface, (WIDTH // 2, 0))

        text = font_small.render("ZOMBIE ZONE", True, RED)
        self.screen.blit(text, (WIDTH * 3 // 4 - 70, 20))

        # Draw player zone at bottom
        pygame.draw.rect(self.screen, (100, 100, 100), (0, HEIGHT - 80, WIDTH, 80))
        pygame.draw.line(self.screen, WHITE, (0, HEIGHT - 80), (WIDTH, HEIGHT - 80), 2)

        # Draw powerups
        for powerup in self.powerups:
            powerup.draw(self.screen)

        # Draw zombies
        for zombie in self.zombies:
            zombie.draw(self.screen)

        # Draw bullets
        for bullet in self.bullets:
            bullet.draw(self.screen)

        # Draw allied shooters
        for shooter in self.allied_shooters:
            shooter.draw(self.screen)

        # Draw player
        self.player.draw(self.screen)

        # UI
        font_large = pygame.font.Font(None, 48)
        font_medium = pygame.font.Font(None, 32)

        # Health bar
        bar_width = 300
        bar_height = 25
        health_ratio = max(0, self.health / self.max_health)
        bar_x = WIDTH // 2 - bar_width // 2
        bar_y = HEIGHT - 70
        pygame.draw.rect(self.screen, RED, (bar_x, bar_y, bar_width, bar_height))
        pygame.draw.rect(self.screen, GREEN, (bar_x, bar_y, bar_width * health_ratio, bar_height))
        pygame.draw.rect(self.screen, WHITE, (bar_x, bar_y, bar_width, bar_height), 3)

        health_text = font_small.render(f"HP: {int(self.health)}", True, WHITE)
        self.screen.blit(health_text, (bar_x + bar_width // 2 - 30, bar_y + 3))

        # Top UI panel
        panel_height = 80
        pygame.draw.rect(self.screen, (40, 40, 40), (0, 0, WIDTH, panel_height))
        pygame.draw.line(self.screen, WHITE, (0, panel_height), (WIDTH, panel_height), 2)

        # Stats
        score_text = font_medium.render(f"Score: {self.score}", True, WHITE)
        self.screen.blit(score_text, (20, 55))

        batch_text = font_medium.render(f"Batch: {self.zombies_in_current_batch}/100", True, YELLOW)
        self.screen.blit(batch_text, (250, 55))

        rounds_text = font_medium.render(f"Rounds: {self.completed_batches}", True, GREEN)
        self.screen.blit(rounds_text, (480, 55))

        # Show health and speed multipliers
        health_mult = self.get_health_multiplier()
        speed_mult = self.get_speed_multiplier()
        mult_text = font_medium.render(f"HP x{health_mult:.1f}", True, RED)
        self.screen.blit(mult_text, (680, 55))

        speed_text = font_medium.render(f"SPD x{speed_mult:.1f}", True, YELLOW)
        self.screen.blit(speed_text, (820, 55))

        shooters_text = font_medium.render(f"Shooters: {len(self.allied_shooters) + 1}/21", True, CYAN)
        self.screen.blit(shooters_text, (WIDTH - 270, 55))

        damage_text = font_medium.render(f"DMG: {self.player.damage}", True, ORANGE)
        self.screen.blit(damage_text, (WIDTH - 500, 55))

        # Fan indicator
        if self.fan_active:
            fan_time_left = self.fan_duration / 60
            fan_text = font_medium.render(f"FAN: {fan_time_left:.1f}s", True, CYAN)
            self.screen.blit(fan_text, (20, 20))

            # Draw fan visual effect
            for i in range(3):
                alpha_surface = pygame.Surface((WIDTH, 30))
                alpha_surface.set_alpha(30)
                alpha_surface.fill(CYAN)
                offset = (pygame.time.get_ticks() * 2 + i * 100) % HEIGHT
                self.screen.blit(alpha_surface, (0, offset))

        # Special warnings
        next_wave_in = 10 - (self.completed_batches % 10)
        if next_wave_in <= 2 and next_wave_in > 0:
            warning_text = font_medium.render(f"SPECIAL WAVE IN {next_wave_in} ROUNDS!", True, RED)
            text_rect = warning_text.get_rect(center=(WIDTH // 2, 100))
            # Flashing effect
            if pygame.time.get_ticks() % 1000 < 500:
                self.screen.blit(warning_text, text_rect)

        if len(self.allied_shooters) >= 20 and not self.boss_spawned_at_20:
            warning_text = font_medium.render("BOSS INCOMING!", True, PURPLE)
            text_rect = warning_text.get_rect(center=(WIDTH // 2, 100))
            self.screen.blit(warning_text, text_rect)

        if self.player.damage >= 25 and not self.damage_25_wave_spawned:
            warning_text = font_medium.render("MASSIVE WAVE INCOMING!", True, RED)
            text_rect = warning_text.get_rect(center=(WIDTH // 2, 100))
            self.screen.blit(warning_text, text_rect)

        # Game over screen
        if self.game_over:
            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(200)
            overlay.fill(BLACK)
            self.screen.blit(overlay, (0, 0))

            game_over_text = font_large.render("GAME OVER", True, RED)
            text_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 80))
            self.screen.blit(game_over_text, text_rect)

            final_score = font_medium.render(f"Final Score: {self.score}", True, WHITE)
            score_rect = final_score.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 20))
            self.screen.blit(final_score, score_rect)

            final_kills = font_medium.render(f"Total Kills: {self.zombies_killed}", True, WHITE)
            kills_rect = final_kills.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 20))
            self.screen.blit(final_kills, kills_rect)

            final_shooters = font_medium.render(f"Max Shooters: {len(self.allied_shooters) + 1}", True, CYAN)
            shooters_rect = final_shooters.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 60))
            self.screen.blit(final_shooters, shooters_rect)

            restart_text = font_small.render("Press R to Restart", True, YELLOW)
            restart_rect = restart_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 110))
            self.screen.blit(restart_text, restart_rect)

        pygame.display.flip()

    def restart(self):
        self.__init__()

    def run(self):
        # Start spawning

        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_r and self.game_over:
                        self.restart()

            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()