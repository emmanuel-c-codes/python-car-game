import pygame
import random
import sys
import asyncio

# Initialize Pygame
pygame.init()

# Screen dimensions and setup
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Car Dodger")

# Colors
GRAY = (50, 50, 50)
WHITE = (255, 255, 255)
BLUE = (30, 144, 255)
RED = (220, 20, 60)
YELLOW = (255, 215, 0)

# Clock & FPS
clock = pygame.time.Clock()
FPS = 60

# Car dimensions
CAR_WIDTH = 40
CAR_HEIGHT = 70
enemy_width = 40
enemy_height = 70

font = pygame.font.SysFont(None, 36)
small_font = pygame.font.SysFont(None, 28)

def draw_player(x, y):
    pygame.draw.rect(screen, BLUE, (x, y, CAR_WIDTH, CAR_HEIGHT), border_radius=6)

def draw_enemy(x, y):
    pygame.draw.rect(screen, RED, (x, y, enemy_width, enemy_height), border_radius=6)

def draw_game_over(score):
    game_over_font = pygame.font.SysFont(None, 48)
    text = game_over_font.render("GAME OVER", True, RED)
    score_text = font.render(f"Final Score: {score}", True, WHITE)
    restart_text = small_font.render("Press 'R' to Restart", True, YELLOW)
    
    screen.blit(text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 - 60))
    screen.blit(score_text, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2))
    screen.blit(restart_text, (SCREEN_WIDTH // 2 - 95, SCREEN_HEIGHT // 2 + 50))

async def main():
    def reset_game():
        player_x = (SCREEN_WIDTH // 2) - (CAR_WIDTH // 2)
        player_y = SCREEN_HEIGHT - CAR_HEIGHT - 20
        enemy_x = random.randint(50, SCREEN_WIDTH - 50 - enemy_width)
        enemy_y = -enemy_height
        enemy_speed = 7
        score = 0
        return player_x, player_y, enemy_x, enemy_y, enemy_speed, score

    player_x, player_y, enemy_x, enemy_y, enemy_speed, score = reset_game()
    player_speed = 6
    line_y = 0
    game_over = False
    running = True

    while running:
        clock.tick(FPS)
        
        # 1. Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and game_over:
                    player_x, player_y, enemy_x, enemy_y, enemy_speed, score = reset_game()
                    game_over = False

        if not game_over:
            # 2. Controls
            keys = pygame.key.get_pressed()
            if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and player_x > 50:
                player_x -= player_speed
            if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and player_x < SCREEN_WIDTH - 50 - CAR_WIDTH:
                player_x += player_speed

            # 3. Update Positions
            enemy_y += enemy_speed
            if enemy_y > SCREEN_HEIGHT:
                enemy_y = -enemy_height
                enemy_x = random.randint(50, SCREEN_WIDTH - 50 - enemy_width)
                score += 1
                if score % 5 == 0:
                    enemy_speed += 0.5

            line_y += enemy_speed
            if line_y >= 40:
                line_y = 0

            # 4. Collision Detection
            player_rect = pygame.Rect(player_x, player_y, CAR_WIDTH, CAR_HEIGHT)
            enemy_rect = pygame.Rect(enemy_x, enemy_y, enemy_width, enemy_height)
            
            if player_rect.colliderect(enemy_rect):
                game_over = True

        # 5. Drawing elements
        screen.fill(GRAY)
        pygame.draw.rect(screen, WHITE, (40, 0, 10, SCREEN_HEIGHT))
        pygame.draw.rect(screen, WHITE, (SCREEN_WIDTH - 50, 0, 10, SCREEN_HEIGHT))

        for i in range(-40, SCREEN_HEIGHT, 40):
            pygame.draw.rect(screen, YELLOW, (SCREEN_WIDTH // 2 - 5, i + line_y, 10, 20))

        draw_player(player_x, player_y)
        draw_enemy(enemy_x, enemy_y)

        score_surface = font.render(f"Score: {score}", True, WHITE)
        screen.blit(score_surface, (10, 10))

        if game_over:
            draw_game_over(score)

        pygame.display.update()
        await asyncio.sleep(0)  # Necessary for WebAssembly/Pygbag

    pygame.quit()

asyncio.run(main())