import pygame
import random
import math

pygame.init()

# Constants
WIDTH, HEIGHT = 1000, 700
FPS = 60

# Colors
SKY_BLUE = (135, 206, 235)
GRASS_GREEN = (34, 139, 34)
YELLOW = (255, 255, 0)
GOLD = (255, 215, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BROWN = (139, 69, 19)
RED = (220, 20, 60)
LIGHT_BLUE = (173, 216, 230)
DARK_GREEN = (0, 100, 0)
ORANGE = (255, 165, 0)


class Customer:
    def __init__(self, stand_x, stand_y):
        self.x = -50
        self.y = stand_y + 60
        self.target_x = stand_x - 100 + random.randint(-30, 30)
        self.speed = random.uniform(1.5, 2.5)
        self.waiting = False
        self.served = False
        self.money_amount = 0
        self.color = random.choice([(100, 150, 200), (200, 100, 150), (150, 200, 100)])

    def update(self):
        if not self.waiting and not self.served:
            if self.x < self.target_x:
                self.x += self.speed
            else:
                self.waiting = True
        elif self.served:
            self.x += self.speed * 1.5

    def draw(self, screen):
        # Body
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 15)
        pygame.draw.rect(screen, self.color, (int(self.x - 10), int(self.y), 20, 30))
        # Head
        pygame.draw.circle(screen, (255, 220, 177), (int(self.x), int(self.y - 20)), 12)

        if self.money_amount > 0:
            font = pygame.font.Font(None, 20)
            text = font.render(f"+${self.money_amount}", True, GOLD)
            screen.blit(text, (int(self.x - 20), int(self.y - 50)))


class LemonadeStand:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.level = 1
        self.serve_timer = 0
        self.serve_interval = 120  # frames

    def draw(self, screen):
        # Stand base
        stand_width = 80 + (self.level * 10)
        stand_height = 60 + (self.level * 5)

        # Counter
        pygame.draw.rect(screen, BROWN, (self.x - stand_width // 2, self.y, stand_width, stand_height))

        # Roof
        roof_points = [
            (self.x - stand_width // 2 - 10, self.y),
            (self.x + stand_width // 2 + 10, self.y),
            (self.x, self.y - 40 - self.level * 5)
        ]
        pygame.draw.polygon(screen, RED, roof_points)

        # Sign
        sign_color = YELLOW if self.level < 3 else GOLD
        pygame.draw.rect(screen, sign_color, (self.x - 30, self.y - 20, 60, 15))

        font = pygame.font.Font(None, 16)
        text = font.render("LEMONADE", True, BLACK)
        screen.blit(text, (self.x - 28, self.y - 18))

        # Level indicator
        font = pygame.font.Font(None, 24)
        text = font.render(f"Lvl {self.level}", True, WHITE)
        screen.blit(text, (self.x - 20, self.y + stand_height + 5))

        # Decorations based on level
        if self.level >= 3:
            # Fancy decorations
            pygame.draw.circle(screen, ORANGE, (self.x - stand_width // 2 + 10, self.y + 20), 8)
            pygame.draw.circle(screen, ORANGE, (self.x + stand_width // 2 - 10, self.y + 20), 8)

        if self.level >= 5:
            # Premium flag
            pygame.draw.line(screen, BLACK, (self.x, self.y - 40 - self.level * 5),
                             (self.x, self.y - 60 - self.level * 5), 2)
            pygame.draw.polygon(screen, GOLD, [
                (self.x, self.y - 60 - self.level * 5),
                (self.x + 15, self.y - 55 - self.level * 5),
                (self.x, self.y - 50 - self.level * 5)
            ])


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.money = 0
        self.money_per_customer = 10
        self.auto_collect = False

    def draw(self, screen):
        # Player character (business owner)
        pygame.draw.circle(screen, (255, 220, 177), (int(self.x), int(self.y - 20)), 15)
        pygame.draw.rect(screen, (50, 50, 200), (int(self.x - 12), int(self.y), 24, 35))
        pygame.draw.circle(screen, BLACK, (int(self.x - 5), int(self.y - 23)), 3)
        pygame.draw.circle(screen, BLACK, (int(self.x + 5), int(self.y - 23)), 3)


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Business Empire Tycoon")
        self.clock = pygame.time.Clock()
        self.running = True

        self.stand = LemonadeStand(WIDTH // 2, HEIGHT - 250)
        self.player = Player(WIDTH // 2 + 100, HEIGHT - 180)
        self.customers = []
        self.spawn_timer = 0
        self.spawn_interval = 180

        self.upgrade_costs = {
            'stand': 100,
            'speed': 200,
            'income': 150,
            'auto': 500
        }

    def spawn_customer(self):
        if len(self.customers) < 5:
            self.customers.append(Customer(self.stand.x, self.stand.y))

    def serve_customers(self):
        for customer in self.customers:
            if customer.waiting and not customer.served:
                customer.served = True
                customer.money_amount = self.player.money_per_customer
                self.player.money += self.player.money_per_customer
                break

    def update(self):
        # Spawn customers
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_customer()
            self.spawn_timer = 0

        # Update customers
        for customer in self.customers:
            customer.update()

        # Remove customers that left
        self.customers = [c for c in self.customers if c.x < WIDTH + 50]

        # Auto-serve customers
        self.stand.serve_timer += 1
        if self.stand.serve_timer >= self.stand.serve_interval:
            self.serve_customers()
            self.stand.serve_timer = 0

    def draw(self):
        # Sky
        self.screen.fill(SKY_BLUE)

        # Ground
        pygame.draw.rect(self.screen, GRASS_GREEN, (0, HEIGHT - 200, WIDTH, 200))

        # Path
        pygame.draw.rect(self.screen, (169, 169, 169), (0, HEIGHT - 160, WIDTH, 60))

        # Draw stand
        self.stand.draw(self.screen)

        # Draw customers
        for customer in self.customers:
            customer.draw(self.screen)

        # Draw player
        self.player.draw(self.screen)

        # UI Panel
        panel_height = 150
        pygame.draw.rect(self.screen, (50, 50, 50), (0, 0, WIDTH, panel_height))
        pygame.draw.rect(self.screen, WHITE, (0, panel_height - 5, WIDTH, 5))

        # Money display
        font_big = pygame.font.Font(None, 48)
        money_text = font_big.render(f"${self.player.money}", True, GOLD)
        self.screen.blit(money_text, (20, 20))

        # Stats
        font_small = pygame.font.Font(None, 28)
        stats = [
            f"Income/Customer: ${self.player.money_per_customer}",
            f"Stand Level: {self.stand.level}",
            f"Customers Waiting: {sum(1 for c in self.customers if c.waiting)}"
        ]

        for i, stat in enumerate(stats):
            text = font_small.render(stat, True, WHITE)
            self.screen.blit(text, (20, 80 + i * 25))

        # Upgrade buttons
        button_width = 180
        button_height = 50
        button_y = 20
        start_x = 450

        upgrades = [
            ("Upgrade Stand", self.upgrade_costs['stand'], 'stand'),
            ("Faster Service", self.upgrade_costs['speed'], 'speed'),
            ("More Income", self.upgrade_costs['income'], 'income'),
            ("Auto Collect", self.upgrade_costs['auto'], 'auto')
        ]

        font_btn = pygame.font.Font(None, 22)

        for i, (name, cost, upgrade_type) in enumerate(upgrades):
            x = start_x + (i % 2) * (button_width + 10)
            y = button_y + (i // 2) * (button_height + 10)

            color = DARK_GREEN if self.player.money >= cost else (100, 100, 100)
            pygame.draw.rect(self.screen, color, (x, y, button_width, button_height), border_radius=5)
            pygame.draw.rect(self.screen, WHITE, (x, y, button_width, button_height), 2, border_radius=5)

            text = font_btn.render(name, True, WHITE)
            text_rect = text.get_rect(center=(x + button_width // 2, y + button_height // 2 - 10))
            self.screen.blit(text, text_rect)

            cost_text = font_btn.render(f"${cost}", True, YELLOW)
            cost_rect = cost_text.get_rect(center=(x + button_width // 2, y + button_height // 2 + 12))
            self.screen.blit(cost_text, cost_rect)

        pygame.display.flip()

    def handle_upgrade(self, upgrade_type):
        cost = self.upgrade_costs[upgrade_type]

        if self.player.money >= cost:
            self.player.money -= cost

            if upgrade_type == 'stand':
                self.stand.level += 1
                self.upgrade_costs['stand'] = int(self.upgrade_costs['stand'] * 1.5)

            elif upgrade_type == 'speed':
                self.stand.serve_interval = max(30, self.stand.serve_interval - 20)
                self.upgrade_costs['speed'] = int(self.upgrade_costs['speed'] * 1.5)

            elif upgrade_type == 'income':
                self.player.money_per_customer += 5
                self.upgrade_costs['income'] = int(self.upgrade_costs['income'] * 1.5)

            elif upgrade_type == 'auto':
                self.player.auto_collect = True

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    mx, my = event.pos

                    # Check upgrade buttons
                    button_width = 180
                    button_height = 50
                    button_y = 20
                    start_x = 450

                    upgrades = ['stand', 'speed', 'income', 'auto']

                    for i, upgrade_type in enumerate(upgrades):
                        x = start_x + (i % 2) * (button_width + 10)
                        y = button_y + (i // 2) * (button_height + 10)

                        if x <= mx <= x + button_width and y <= my <= y + button_height:
                            self.handle_upgrade(upgrade_type)

            self.update()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()