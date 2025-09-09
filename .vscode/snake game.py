import pygame
import random
import os

pygame.init()
screen = pygame.display.set_mode((400, 400))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

snake = [(200, 200)]
snake_dir = (0, 0)
food = pygame.Rect(random.randrange(0, 300, 20), 
                   random.randrange(0, 300, 20), 20, 20)

score = 0
game_over = False

font = pygame.font.Font(None, 36)

high_score_file = "snake_highscore.txt"
if os.path.exists(high_score_file):
    with open(high_score_file, "r") as f:
        high_score = int(f.read())
else:
    high_score = 0

def place_food():
    """Place food not overlapping the snake."""
    while True:
        x = random.randrange(0, 380, 20)
        y = random.randrange(0, 380, 20)
        new_food = pygame.Rect(x, y, 20, 20)
        if new_food.topleft not in snake:
            return new_food
        
def reset_game():
    """Reset game to start state"""
    global snake, snake_dir, food, score, game_over
    snake = [(200, 200)]
    snake_dir = (0, 0)
    food = place_food()
    score = 0
    game_over = False


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] and snake_dir != (0, 20):
        snake_dir = (0, -20)
    elif keys[pygame.K_DOWN] and snake_dir != (0, -20):
        snake_dir = (0, 20)
    elif keys[pygame.K_LEFT] and snake_dir != (20, 0):
        snake_dir = (-20, 0)
    elif keys[pygame.K_RIGHT] and snake_dir != (-20, 0):
        snake_dir = (20, 0)
 
    if not game_over:
        head = (snake[0][0] + snake_dir[0],
                snake[0][1] + snake_dir[1])
        snake.insert(0, head)

        if pygame.Rect(head, (20, 20)).colliderect(food):
            score += 1
            food = place_food() 
        else:
            snake.pop()

        if (head in snake[1:] or
            head[0] < 0 or head[0] >= 400 or
            head[1] < 0 or head[1] >= 400):
            game_over = True

            if score > high_score:
                high_score = score
                with open(high_score_file, "w") as f:
                    f.write(str(high_score))

        else: 
            if keys[pygame.K_SPACE]:
                reset_game()
    

    screen.fill((0, 0, 0))
    for pos in snake:
        pygame.draw.rect(screen, (0, 255, 0), (pos[0], pos[1], 20, 20))
    pygame.draw.rect(screen, (255, 0, 0), food)

    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    high_score_text = font.render(f"High Score: {high_score}", True, (255, 255, 0))
    screen.blit(score_text, (10, 10))
    screen.blit(high_score_text, (10, 40))

    if game_over:
        over_text = font.render("GAME OVER", True, (255, 0, 0))
        restart_text = font.render("Press SPACE to Restart", True, (0, 255, 0))
        screen.blit(over_text, (120, 150))
        screen.blit(restart_text, (60, 200))

    pygame.display.flip()
    clock.tick(15) 

pygame.quit()