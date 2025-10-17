import pygame
import sys
import math

pygame.init()

# Constants
WIDTH, HEIGHT = 1200, 700
FPS = 60
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (100, 100, 100)
GREEN = (50, 200, 50)
DARK_GREEN = (30, 150, 30)
GOLD = (255, 215, 0)
BLUE = (100, 150, 255)
RED = (255, 100, 100)

# Business types
BUSINESSES = [
    {"name": "Lemonade Stand", "base_cost": 10, "base_income": 1, "icon": "🍋"},
    {"name": "Food Truck", "base_cost": 100, "base_income": 10, "icon": "🚚"},
    {"name": "Coffee Shop", "base_cost": 1000, "base_income": 100, "icon": "☕"},
    {"name": "Restaurant", "base_cost": 10000, "base_income": 1000, "icon": "🍽️"},
    {"name": "Tech Startup", "base_cost": 100000, "base_income": 10000, "icon": "💻"},
    {"name": "Real Estate", "base_cost": 1000000, "base_income": 100000, "icon": "🏢"},
    {"name": "Bank", "base_cost": 10000000, "base_income": 1000000, "icon": "🏦"},
    {"name": "Corporation", "base_cost": 100000000, "base_income": 10000000, "icon": "🌐"},
]


class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Business Empire Tycoon")
        self.clock = pygame.time.Clock()
        self.font_large = pygame.font.Font(None, 48)
        self.font_medium = pygame.font.Font(None, 32)
        self.font_small = pygame.font.Font(None, 24)

        self.money = 50
        self.total_income = 0
        self.businesses = []

        for biz in BUSINESSES:
            self.businesses.append({
                "name": biz["name"],
                "icon": biz["icon"],
                "base_cost": biz["base_cost"],
                "base_income": biz["base_income"],
                "owned": 0,
                "level": 1
            })

        self.scroll_offset = 0
        self.max_scroll = 0

    def format_number(self, num):
        """Format large numbers with suffixes"""
        if num < 1000:
            return f"${num:.0f}"
        elif num < 1000000:
            return f"${num / 1000:.1f}K"
        elif num < 1000000000:
            return f"${num / 1000000:.1f}M"
        elif num < 1000000000000:
            return f"${num / 1000000000:.1f}B"
        else:
            return f"${num / 1000000000000:.1f}T"

    def get_cost(self, business):
        """Calculate cost with scaling"""
        return int(business["base_cost"] * (1.15 ** business["owned"]))

    def get_income(self, business):
        """Calculate income per second"""
        return business["base_income"] * business["owned"] * business["level"]

    def buy_business(self, idx):
        """Purchase a business"""
        business = self.businesses[idx]
        cost = self.get_cost(business)

        if self.money >= cost:
            self.money -= cost
            business["owned"] += 1
            return True
        return False

    def upgrade_business(self, idx):
        """Upgrade a business to double its income"""
        business = self.businesses[idx]
        upgrade_cost = business["base_cost"] * business["level"] * 10

        if self.money >= upgrade_cost and business["owned"] > 0:
            self.money -= upgrade_cost
            business["level"] += 1
            return True
        return False

    def draw_button(self, x, y, w, h, text, color, text_color=BLACK):
        """Draw a button and return if it was clicked"""
        mouse = pygame.mouse.get_pos()
        click = pygame.mouse.get_pressed()[0]

        hover = x < mouse[0] < x + w and y < mouse[1] < y + h

        if hover:
            pygame.draw.rect(self.screen, tuple(min(c + 30, 255) for c in color), (x, y, w, h), border_radius=5)
        else:
            pygame.draw.rect(self.screen, color, (x, y, w, h), border_radius=5)

        pygame.draw.rect(self.screen, BLACK, (x, y, w, h), 2, border_radius=5)

        text_surf = self.font_small.render(text, True, text_color)
        text_rect = text_surf.get_rect(center=(x + w // 2, y + h // 2))
        self.screen.blit(text_surf, text_rect)

        return hover and click

    def draw(self):
        """Draw the game"""
        self.screen.fill(WHITE)

        # Header
        pygame.draw.rect(self.screen, GOLD, (0, 0, WIDTH, 100))
        pygame.draw.rect(self.screen, BLACK, (0, 0, WIDTH, 100), 3)

        # Title
        title = self.font_large.render("💰 Business Empire Tycoon 💰", True, BLACK)
        self.screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 15))

        # Money display
        money_text = self.font_medium.render(f"Money: {self.format_number(self.money)}", True, BLACK)
        self.screen.blit(money_text, (20, 60))

        # Income display
        income_text = self.font_medium.render(f"Income: {self.format_number(self.total_income)}/sec", True, GREEN)
        self.screen.blit(income_text, (WIDTH - 300, 60))

        # Business list
        y_pos = 120 - self.scroll_offset
        visible_businesses = 0

        for idx, business in enumerate(self.businesses):
            if y_pos > HEIGHT:
                break
            if y_pos > 100:
                visible_businesses += 1

                # Business card
                card_height = 100
                pygame.draw.rect(self.screen, GRAY, (20, y_pos, WIDTH - 40, card_height), border_radius=10)
                pygame.draw.rect(self.screen, BLACK, (20, y_pos, WIDTH - 40, card_height), 3, border_radius=10)

                # Icon
                icon_text = self.font_large.render(business["icon"], True, BLACK)
                self.screen.blit(icon_text, (40, y_pos + 25))

                # Name
                name_text = self.font_medium.render(business["name"], True, BLACK)
                self.screen.blit(name_text, (120, y_pos + 15))

                # Owned count
                owned_text = self.font_small.render(f"Owned: {business['owned']}", True, DARK_GRAY)
                self.screen.blit(owned_text, (120, y_pos + 50))

                # Level
                level_text = self.font_small.render(f"Level: {business['level']}", True, DARK_GRAY)
                self.screen.blit(level_text, (120, y_pos + 75))

                # Income
                income = self.get_income(business)
                income_text = self.font_small.render(f"+{self.format_number(income)}/s", True, GREEN)
                self.screen.blit(income_text, (400, y_pos + 40))

                # Buy button
                cost = self.get_cost(business)
                can_afford = self.money >= cost
                buy_color = GREEN if can_afford else RED

                if self.draw_button(600, y_pos + 20, 200, 35, f"Buy: {self.format_number(cost)}", buy_color, WHITE):
                    if can_afford:
                        self.buy_business(idx)

                # Upgrade button
                if business["owned"] > 0:
                    upgrade_cost = business["base_cost"] * business["level"] * 10
                    can_upgrade = self.money >= upgrade_cost
                    upgrade_color = BLUE if can_upgrade else DARK_GRAY

                    if self.draw_button(820, y_pos + 20, 200, 35, f"Upgrade: {self.format_number(upgrade_cost)}",
                                        upgrade_color, WHITE):
                        if can_upgrade:
                            self.upgrade_business(idx)

                    upgrade_info = self.font_small.render("(2x income)", True, DARK_GRAY)
                    self.screen.blit(upgrade_info, (820, y_pos + 60))

            y_pos += 120

        # Update max scroll
        self.max_scroll = max(0, y_pos - HEIGHT + 20)

    def run(self):
        """Main game loop"""
        running = True
        last_time = pygame.time.get_ticks()

        while running:
            current_time = pygame.time.get_ticks()
            dt = (current_time - last_time) / 1000.0
            last_time = current_time

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEWHEEL:
                    self.scroll_offset -= event.y * 30
                    self.scroll_offset = max(0, min(self.scroll_offset, self.max_scroll))

            # Calculate total income and add money
            self.total_income = sum(self.get_income(b) for b in self.businesses)
            self.money += self.total_income * dt

            self.draw()
            pygame.display.flip()
            self.clock.tick(FPS)

        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()