import pygame
import random
import os

running = True
game_over = False
high_score = 0

if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as f:
        try:
            high_score = int(f.read())
        except:
            high_score = 0
else:
    high_score = 0

pygame.init()
screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()
car = pygame.Rect(290, 540, 30, 60)
obstacles = []
score = 0
font = pygame.font.Font(None, 40)

def reset_game():
    global car, obstacles, score
    car, topleft = (190, 360)
    obstacles.clear()
    score = 0

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if not game_over:
        if keys[pygame.K_LEFT] and car.left > 0:
            car.x -= 6
        if keys[pygame.K_RIGHT] and car.right < 600:
            car.x += 6

        spawn_rate = 0.02 + (score * 0.001)
        if random.random() < spawn_rate:
            obstacles.append(pygame.Rect(
                random.randrange(0, 570, 30), -60, 30, 60))
        
        for obs in obstacles[:]:
            obs.y += 3 + (score // 30)
            if obs.top > 600:
                obstacles.remove(obs)
                score += 1
            if car.colliderect(obs):
                game_over = True
                if score > high_score:
                    high_score = score
                    with open("highscore.txt", "w") as f:
                        f.write(str(high_score))

        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, (0, 255, 0), car)
        for obs in obstacles:
            pygame.draw.rect(screen, (255, 0, 0), obs)

        score_text = font.render(f"Score: {score}", True,
                             (255, 255, 255))
        screen.blit(score_text, (10, 10))

    else:
        screen.fill((0, 0, 0))
        game_over_text = font.render("GAME OVER", True, (255, 0, 0))
        score_text = font.render(f"Final Score: {score}", True, (255, 255, 255))
        restart_text = font.render("Press SPACE to Restart", True, (0, 255, 0))
        high_score_text = font.render(f"High Score: {high_score}", True, (255, 255, 0))

        screen.blit(game_over_text, (200, 220))
        screen.blit(score_text, (220, 270))
        screen.blit(restart_text, (160, 370))
        screen.blit(high_score_text, (210, 320))

        if keys[pygame.K_SPACE]:

            car = pygame.Rect(290, 540, 30, 60)
            obstacles.clear()
            score = 0
            game_over = False
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
