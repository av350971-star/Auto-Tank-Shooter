import pygame
import random
import os

pygame.init()

WIDTH = 700
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
pygame.display.set_caption("Auto Tank Shooter")

clock = pygame.time.Clock()

WHITE = (255,255,255)
RED = (255,0,0)
BLUE = (0,150,255)
BLACK = (0,0,0)
GRAY = (170,170,170)

tank_width = 60
tank_height = 40

tank_x = WIDTH//2
tank_y = HEIGHT - 80

tank_speed = 7

bullets = []
bullet_speed = 40

obstacles = []

score = 0
lives = 3

font = pygame.font.SysFont("Arial",30)

highscore_file = "highscore.txt"
if os.path.exists(highscore_file):
    with open(highscore_file,"r") as f:
        highscore = int(f.read())
else:
    highscore = 0

bullet_timer = 0
paused = False
game_over = False

def reset_game():
    global tank_x, tank_y, bullets, obstacles, score, lives, game_over, bullet_timer
    tank_x = WIDTH//2
    tank_y = HEIGHT - 80
    bullets = []
    obstacles = []
    score = 0
    lives = 3
    game_over = False
    bullet_timer = 0

running = True
while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.VIDEORESIZE:
            WIDTH, HEIGHT = event.w, event.h
            screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
            tank_y = HEIGHT - 80

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_p:
                paused = not paused
            if event.key == pygame.K_r and game_over:
                reset_game()

    if paused or game_over:
        screen.fill(BLACK)
        if paused:
            pause_text = font.render("PAUSED - Press P to Resume", True, WHITE)
            screen.blit(pause_text, (WIDTH//2 - 150, HEIGHT//2))
        elif game_over:
            over_text = font.render("GAME OVER", True, RED)
            restart_text = font.render("Press R to Restart", True, WHITE)
            screen.blit(over_text, (WIDTH//2 - 80, HEIGHT//2 - 40))
            screen.blit(restart_text, (WIDTH//2 - 120, HEIGHT//2))
        pygame.display.update()
        continue

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and tank_x > 0:
        tank_x -= tank_speed
    if keys[pygame.K_RIGHT] and tank_x < WIDTH - tank_width:
        tank_x += tank_speed

    gun_width = 10
    gun_height = 30
    gun_x = tank_x + tank_width//2 - gun_width//2
    gun_y = tank_y - gun_height

    bullet_timer += 1
    if bullet_timer > 15:
        bullets.append([gun_x + gun_width//2, gun_y])
        bullet_timer = 0

    obstacle_speed = 2 + score * 0.05
    spawn_rate = max(25, 100 - score*2)

    if random.randint(1, spawn_rate) == 1:
        x = random.randint(20, WIDTH-20)
        obstacles.append([x,0])

    for bullet in bullets:
        bullet[1] -= bullet_speed

    for obs in obstacles:
        obs[1] += obstacle_speed

    bullets = [b for b in bullets if b[1] > -10]
    obstacles = [o for o in obstacles if o[1] < HEIGHT + 40]

    for bullet in bullets[:]:
        bullet_rect = pygame.Rect(bullet[0]-5, bullet[1]-5, 10, 10)
        for obs in obstacles[:]:
            obs_rect = pygame.Rect(obs[0]-20,obs[1]-20,40,40)
            if bullet_rect.colliderect(obs_rect):
                if bullet in bullets: bullets.remove(bullet)
                if obs in obstacles: obstacles.remove(obs)
                score += 1


                if score > highscore:
                    highscore = score
                    with open(highscore_file,"w") as f:
                        f.write(str(highscore))
                break

    tank_rect = pygame.Rect(tank_x,tank_y,tank_width,tank_height)
    for obs in obstacles[:]:
        obs_rect = pygame.Rect(obs[0]-20,obs[1]-20,40,40)
        if tank_rect.colliderect(obs_rect):
            obstacles.remove(obs)
            lives -= 1
            if lives <= 0:
                game_over = True

    screen.fill(BLACK)
    pygame.draw.rect(screen,BLUE,(tank_x,tank_y,tank_width,tank_height))
    pygame.draw.rect(screen,GRAY,(gun_x,gun_y,gun_width,gun_height))
    for bullet in bullets:
        pygame.draw.circle(screen,WHITE,bullet,5)
    for obs in obstacles:
        pygame.draw.circle(screen,RED,(obs[0],obs[1]),20)
        pygame.draw.circle(screen,WHITE,(obs[0],obs[1]),20,2)

    score_text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(score_text,(10,10))
    high_text = font.render(f"High Score: {highscore}", True, WHITE)
    screen.blit(high_text,(10,40))
    lives_text = font.render(f"Lives: {lives}", True, WHITE)
    screen.blit(lives_text,(10,70))

    pygame.display.update()

pygame.quit()