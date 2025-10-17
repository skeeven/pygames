import pygame
import random
import math

pygame.init()

# Constants
WIDTH, HEIGHT = 1200, 700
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
LIGHT_BROWN = (205, 133, 63)


class LemonTree:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.lemons_available = 3
        self.max_lemons = 3
        self.grow_timer = 0
        self.grow_interval = 300  # frames to grow a lemon

    def update(self):
        if self.lemons_available < self.max_lemons:
            self.grow_timer += 1
            if self.grow_timer >= self.grow_interval:
                self.lemons_available += 1
                self.grow_timer = 0

    def draw(self, screen):
        # Tree trunk
        pygame.draw.rect(screen, BROWN, (self.x - 10, self.y, 20, 40))
        # Tree foliage
        pygame.draw.circle(screen, (34, 139, 34), (self.x, self.y - 20), 40)
        pygame.draw.circle(screen, (0, 100, 0), (self.x - 20, self.y - 10), 30)
        pygame.draw.circle(screen, (0, 100, 0), (self.x + 20, self.y - 10), 30)

        # Draw lemons on tree
        lemon_positions = [(-15, -25), (0, -30), (15, -25)]
        for i in range(self.lemons_available):
            lx, ly = lemon_positions[i]
            pygame.draw.circle(screen, YELLOW, (self.x + lx, self.y + ly), 6)

        # Interaction indicator
        font = pygame.font.Font(None, 20)
        text = font.render(f"Lemons: {self.lemons_available}", True, WHITE)
        text_rect = text.get_rect(center=(self.x, self.y + 50))
        pygame.draw.rect(screen, BLACK, text_rect.inflate(10, 5))
        screen.blit(text, text_rect)


class MoneyPile:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.amount = 0

    def add_money(self, amount):
        self.amount += amount

    def collect(self):
        amount = self.amount
        self.amount = 0
        return amount

    def draw(self, screen):
        if self.amount > 0:
            # Draw money pile
            num_coins = min(5, self.amount // 10 + 1)
            for i in range(num_coins):
                pygame.draw.circle(screen, GOLD, (self.x + i * 5, self.y - i * 3), 8)
                pygame.draw.circle(screen, YELLOW, (self.x + i * 5, self.y - i * 3), 6)

            # Amount text
            font = pygame.font.Font(None, 24)
            text = font.render(f"${self.amount}", True, GOLD)
            text_rect = text.get_rect(center=(self.x, self.y - 30))
            pygame.draw.rect(screen, BLACK, text_rect.inflate(10, 5))
            screen.blit(text, text_rect)


class Customer:
    def __init__(self, stand_x, stand_y):
        self.x = -50
        self.y = stand_y + 40
        self.target_x = stand_x - 80 + random.randint(-20, 20)
        self.speed = random.uniform(1.5, 2.5)
        self.waiting = False
        self.served = False
        self.leaving = False
        self.color = random.choice([(100, 150, 200), (200, 100, 150), (150, 200, 100), (200, 150, 100)])

    def update(self):
        if not self.waiting and not self.leaving:
            if self.x < self.target_x:
                self.x += self.speed
            else:
                self.waiting = True
        elif self.leaving:
            self.x += self.speed * 1.5

    def draw(self, screen):
        # Body
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), 12)
        pygame.draw.rect(screen, self.color, (int(self.x - 8), int(self.y), 16, 25))
        # Head
        pygame.draw.circle(screen, (255, 220, 177), (int(self.x), int(self.y - 18)), 10)

        # Waiting indicator
        if self.waiting:
            pygame.draw.circle(screen, WHITE, (int(self.x), int(self.y - 35)), 8)
            font = pygame.font.Font(None, 16)
            text = font.render("!", True, RED)
            screen.blit(text, (int(self.x - 4), int(self.y - 40)))


class Business:
    def __init__(self, x, y, name, business_type):
        self.x = x
        self.y = y
        self.name = name
        self.type = business_type
        self.level = 1
        self.unlocked = (business_type == "lemonade")

    def draw(self, screen):
        if not self.unlocked:
            # Draw locked business
            pygame.draw.rect(screen, (100, 100, 100), (self.x - 50, self.y, 100, 70), border_radius=5)
            pygame.draw.rect(screen, WHITE, (self.x - 50, self.y, 100, 70), 3, border_radius=5)
            font = pygame.font.Font(None, 20)
            text = font.render("LOCKED", True, WHITE)
            screen.blit(text, (self.x - 30, self.y + 25))
            return

        if self.type == "lemonade":
            stand_width = 80 + (self.level * 10)
            stand_height = 60 + (self.level * 5)

            # Counter
            pygame.draw.rect(screen, BROWN, (self.x - stand_width // 2, self.y, stand_width, stand_height))

            # Roof
            roof_points = [
                (self.x - stand_width // 2 - 10, self.y),
                (self.x + stand_width // 2 + 10, self.y),
                (self.x, self.y - 40 - self.level * 3)
            ]
            pygame.draw.polygon(screen, RED, roof_points)

            # Sign
            sign_color = YELLOW if self.level < 3 else GOLD
            pygame.draw.rect(screen, sign_color, (self.x - 35, self.y - 15, 70, 12))

            font = pygame.font.Font(None, 14)
            text = font.render("LEMONADE", True, BLACK)
            screen.blit(text, (self.x - 32, self.y - 14))

        elif self.type == "coffee":
            # Coffee shop
            pygame.draw.rect(screen, LIGHT_BROWN, (self.x - 60, self.y, 120, 80))
            pygame.draw.rect(screen, (139, 90, 43), (self.x - 60, self.y - 20, 120, 20))

            # Window
            pygame.draw.rect(screen, LIGHT_BLUE, (self.x - 30, self.y + 20, 60, 40))

            font = pygame.font.Font(None, 16)
            text = font.render("COFFEE", True, WHITE)
            screen.blit(text, (self.x - 25, self.y - 15))

        elif self.type == "restaurant":
            # Restaurant
            pygame.draw.rect(screen, (180, 100, 100), (self.x - 80, self.y, 160, 100))

            # Roof
            pygame.draw.polygon(screen, (139, 69, 19), [
                (self.x - 90, self.y),
                (self.x + 90, self.y),
                (self.x, self.y - 40)
            ])

            # Door
            pygame.draw.rect(screen, BROWN, (self.x - 15, self.y + 40, 30, 60))

            font = pygame.font.Font(None, 18)
            text = font.render("RESTAURANT", True, WHITE)
            screen.blit(text, (self.x - 45, self.y - 30))

        # Level indicator
        font = pygame.font.Font(None, 20)
        text = font.render(f"Lvl {self.level}", True, WHITE)
        text_rect = text.get_rect(center=(self.x, self.y + 90))
        pygame.draw.rect(screen, BLACK, text_rect.inflate(10, 5))
        screen.blit(text, text_rect)


class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.target_x = x
        self.target_y = y
        self.speed = 3
        self.money = 0
        self.lemons_carried = 0
        self.max_lemons = 5

    def move_to(self, x, y):
        self.target_x = x
        self.target_y = y

    def update(self):
        dx = self.target_x - self.x
        dy = self.target_y - self.y
        dist = math.sqrt(dx ** 2 + dy ** 2)

        if dist > self.speed:
            self.x += (dx / dist) * self.speed
            self.y += (dy / dist) * self.speed
        else:
            self.x = self.target_x
            self.y = self.target_y

    def is_at_target(self):
        return abs(self.x - self.target_x) < 5 and abs(self.y - self.target_y) < 5

    def draw(self, screen):
        # Player character (business owner)
        pygame.draw.circle(screen, (255, 220, 177), (int(self.x), int(self.y - 20)), 15)
        pygame.draw.rect(screen, (50, 50, 200), (int(self.x - 12), int(self.y), 24, 35))
        pygame.draw.circle(screen, BLACK, (int(self.x - 5), int(self.y - 23)), 3)
        pygame.draw.circle(screen, BLACK, (int(self.x + 5), int(self.y - 23)), 3)

        # Draw lemons being carried
        if self.lemons_carried > 0:
            font = pygame.font.Font(None, 20)
            text = font.render(f"🍋 x{self.lemons_carried}", True, YELLOW)
            screen.blit(text, (int(self.x - 20), int(self.y - 50)))


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Business Empire Tycoon")
        self.clock = pygame.time.Clock()
        self.running = True

        # Game objects
        self.lemon_tree = LemonTree(150, HEIGHT - 200)
        self.businesses = [
            Business(WIDTH // 2, HEIGHT - 250, "Lemonade Stand", "lemonade"),
            Business(WIDTH // 2 + 300, HEIGHT - 250, "Coffee Shop", "coffee"),
            Business(WIDTH // 2 + 600, HEIGHT - 250, "Restaurant", "restaurant")
        ]
        self.current_business = self.businesses[0]
        self.money_pile = MoneyPile(self.current_business.x + 60, self.current_business.y + 40)
        self.player = Player(WIDTH // 2 + 100, HEIGHT - 180)
        self.customers = []
        self.spawn_timer = 0
        self.spawn_interval = 180

        # Upgrades
        self.auto_lemon_picker = False
        self.auto_server = False
        self.auto_money_collector = False

        # Instructions
        self.show_instructions = True

    def spawn_customer(self):
        if len(self.customers) < 3 and self.current_business.unlocked:
            self.customers.append(Customer(self.current_business.x, self.current_business.y))

    def update(self):
        # Update lemon tree
        if self.auto_lemon_picker:
            self.lemon_tree.update()
            if self.player.lemons_carried < self.player.max_lemons and self.lemon_tree.lemons_available > 0:
                self.player.lemons_carried += 1
                self.lemon_tree.lemons_available -= 1
        else:
            self.lemon_tree.update()

        # Spawn customers
        self.spawn_timer += 1
        if self.spawn_timer >= self.spawn_interval:
            self.spawn_customer()
            self.spawn_timer = 0

        # Update customers
        for customer in self.customers:
            customer.update()

            # Auto-serve if enabled
            if self.auto_server and customer.waiting and not customer.leaving and self.player.lemons_carried > 0:
                customer.leaving = True
                self.player.lemons_carried -= 1
                self.money_pile.add_money(10 * self.current_business.level)

        # Auto-collect money
        if self.auto_money_collector and self.money_pile.amount > 0:
            self.player.money += self.money_pile.collect()

        # Remove customers that left
        self.customers = [c for c in self.customers if c.x < WIDTH + 50]

        # Update player
        self.player.update()

    def draw(self):
        # Sky
        self.screen.fill(SKY_BLUE)

        # Ground
        pygame.draw.rect(self.screen, GRASS_GREEN, (0, HEIGHT - 220, WIDTH, 220))

        # Path
        pygame.draw.rect(self.screen, (169, 169, 169), (0, HEIGHT - 180, WIDTH, 70))

        # Draw lemon tree
        self.lemon_tree.draw(self.screen)

        # Draw businesses
        for business in self.businesses:
            business.draw(self.screen)

        # Draw money pile
        self.money_pile.draw(self.screen)

        # Draw customers
        for customer in self.customers:
            customer.draw(self.screen)

        # Draw player
        self.player.draw(self.screen)

        # UI Panel
        panel_height = 120
        pygame.draw.rect(self.screen, (50, 50, 50), (0, 0, WIDTH, panel_height))
        pygame.draw.rect(self.screen, WHITE, (0, panel_height - 5, WIDTH, 5))

        # Money display
        font_big = pygame.font.Font(None, 42)
        money_text = font_big.render(f"${self.player.money}", True, GOLD)
        self.screen.blit(money_text, (20, 15))

        # Stats
        font_small = pygame.font.Font(None, 22)
        stats = [
            f"Lemons: {self.player.lemons_carried}/{self.player.max_lemons}",
            f"Business: {self.current_business.name} (Lvl {self.current_business.level})",
            f"Waiting Customers: {sum(1 for c in self.customers if c.waiting)}"
        ]

        for i, stat in enumerate(stats):
            text = font_small.render(stat, True, WHITE)
            self.screen.blit(text, (20, 65 + i * 20))

        # Upgrade buttons
        button_width = 160
        button_height = 45
        button_y = 15
        start_x = 450

        upgrades = [
            ("Auto Lemon", 100, 'auto_lemon', not self.auto_lemon_picker),
            ("Auto Serve", 200, 'auto_serve', not self.auto_server),
            ("Auto Collect", 150, 'auto_collect', not self.auto_money_collector),
            ("Upgrade Stand", 250, 'upgrade_stand', True),
            ("Coffee Shop", 500, 'unlock_coffee', not self.businesses[1].unlocked),
            ("Restaurant", 1500, 'unlock_restaurant', not self.businesses[2].unlocked)
        ]

        font_btn = pygame.font.Font(None, 18)

        for i, (name, cost, upgrade_type, available) in enumerate(upgrades):
            if not available:
                continue

            x = start_x + (i % 4) * (button_width + 10)
            y = button_y + (i // 4) * (button_height + 10)

            color = DARK_GREEN if self.player.money >= cost else (100, 100, 100)
            pygame.draw.rect(self.screen, color, (x, y, button_width, button_height), border_radius=5)
            pygame.draw.rect(self.screen, WHITE, (x, y, button_width, button_height), 2, border_radius=5)

            text = font_btn.render(name, True, WHITE)
            text_rect = text.get_rect(center=(x + button_width // 2, y + button_height // 2 - 8))
            self.screen.blit(text, text_rect)

            cost_text = font_btn.render(f"${cost}", True, YELLOW)
            cost_rect = cost_text.get_rect(center=(x + button_width // 2, y + button_height // 2 + 10))
            self.screen.blit(cost_text, cost_rect)

        # Instructions
        if self.show_instructions:
            inst_box = pygame.Rect(WIDTH - 320, HEIGHT - 150, 300, 130)
            pygame.draw.rect(self.screen, (0, 0, 0, 200), inst_box, border_radius=10)
            pygame.draw.rect(self.screen, WHITE, inst_box, 2, border_radius=10)

            font_inst = pygame.font.Font(None, 20)
            instructions = [
                "CONTROLS:",
                "Click to move player",
                "Walk to lemon tree to pick",
                "Walk to stand to serve",
                "Walk to money pile to collect",
                "Buy upgrades to automate!"
            ]

            for i, line in enumerate(instructions):
                text = font_inst.render(line, True, WHITE)
                self.screen.blit(text, (WIDTH - 310, HEIGHT - 140 + i * 20))

        pygame.display.flip()

    def handle_click(self, pos):
        mx, my = pos

        # Check if clicking on upgrade buttons
        button_width = 160
        button_height = 45
        button_y = 15
        start_x = 450

        upgrades = [
            ('auto_lemon', 100, not self.auto_lemon_picker),
            ('auto_serve', 200, not self.auto_server),
            ('auto_collect', 150, not self.auto_money_collector),
            ('upgrade_stand', 250, True),
            ('unlock_coffee', 500, not self.businesses[1].unlocked),
            ('unlock_restaurant', 1500, not self.businesses[2].unlocked)
        ]

        for i, (upgrade_type, cost, available) in enumerate(upgrades):
            if not available:
                continue

            x = start_x + (i % 4) * (button_width + 10)
            y = button_y + (i // 4) * (button_height + 10)

            if x <= mx <= x + button_width and y <= my <= y + button_height:
                self.handle_upgrade(upgrade_type, cost)
                return

        # Check if clicking on game objects
        if my > 120:  # Below UI panel
            # Check lemon tree
            if not self.auto_lemon_picker:
                dist_to_tree = math.sqrt((mx - self.lemon_tree.x) ** 2 + (my - self.lemon_tree.y) ** 2)
                if dist_to_tree < 50:
                    self.player.move_to(self.lemon_tree.x + 50, self.lemon_tree.y)
                    self.show_instructions = False
                    return

            # Check money pile
            if not self.auto_money_collector:
                dist_to_money = math.sqrt((mx - self.money_pile.x) ** 2 + (my - self.money_pile.y) ** 2)
                if dist_to_money < 40:
                    self.player.move_to(self.money_pile.x, self.money_pile.y - 20)
                    self.show_instructions = False
                    return

            # Check stand for serving
            if not self.auto_server:
                dist_to_stand = math.sqrt((mx - self.current_business.x) ** 2 + (my - self.current_business.y) ** 2)
                if dist_to_stand < 80:
                    self.player.move_to(self.current_business.x + 40, self.current_business.y + 40)
                    self.show_instructions = False
                    return

            # Otherwise just move there
            self.player.move_to(mx, my)
            self.show_instructions = False

    def handle_upgrade(self, upgrade_type, cost):
        if self.player.money >= cost:
            self.player.money -= cost

            if upgrade_type == 'auto_lemon':
                self.auto_lemon_picker = True

            elif upgrade_type == 'auto_serve':
                self.auto_server = True

            elif upgrade_type == 'auto_collect':
                self.auto_money_collector = True

            elif upgrade_type == 'upgrade_stand':
                self.current_business.level += 1

            elif upgrade_type == 'unlock_coffee':
                self.businesses[1].unlocked = True

            elif upgrade_type == 'unlock_restaurant':
                self.businesses[2].unlocked = True

    def check_interactions(self):
        if not self.player.is_at_target():
            return

        # Check if at lemon tree
        dist_to_tree = math.sqrt((self.player.x - self.lemon_tree.x) ** 2 +
                                 (self.player.y - self.lemon_tree.y) ** 2)
        if dist_to_tree < 60 and self.player.lemons_carried < self.player.max_lemons and self.lemon_tree.lemons_available > 0:
            self.player.lemons_carried += 1
            self.lemon_tree.lemons_available -= 1

        # Check if at stand to serve
        dist_to_stand = math.sqrt((self.player.x - self.current_business.x) ** 2 +
                                  (self.player.y - self.current_business.y) ** 2)
        if dist_to_stand < 80 and self.player.lemons_carried > 0:
            for customer in self.customers:
                if customer.waiting and not customer.leaving:
                    customer.leaving = True
                    self.player.lemons_carried -= 1
                    self.money_pile.add_money(10 * self.current_business.level)
                    break

        # Check if at money pile
        dist_to_money = math.sqrt((self.player.x - self.money_pile.x) ** 2 +
                                  (self.player.y - self.money_pile.y) ** 2)
        if dist_to_money < 40 and self.money_pile.amount > 0:
            self.player.money += self.money_pile.collect()

    def run(self):
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if event.type == pygame.MOUSEBUTTONDOWN:
                    self.handle_click(event.pos)

            self.update()
            self.check_interactions()
            self.draw()
            self.clock.tick(FPS)

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()