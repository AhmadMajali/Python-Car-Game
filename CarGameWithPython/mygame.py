import pygame
import random
import time
from player import Player
from road import Road
from obstacle import Obstacle
from functions import print_Cur_Time, print_Score, print_End_text

pygame.init()
SCREEN = WIDTH, HEIGHT = 288, 512
win = pygame.display.set_mode(SCREEN)

clock = pygame.time.Clock()
FPS = 60

bType = random.randint(1, 2)
bg = pygame.image.load(f'CarGameWithPython\BGs\\bg{bType}.jpg')
bg = pygame.transform.scale(bg, (WIDTH, HEIGHT))

player = Player(100, HEIGHT - 120, 0)
road = Road()
speed = 3
obstacles = []
score = 0
start_time = time.time()
running = True

while running:
    Time = time.time() - start_time
    Time = round(Time, 2)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_q:
                running = False

    win.blit(bg, (0, 0))
    road.update(speed)
    road.draw(win)
    print_Cur_Time(win, Time)  
    print_Score(win, score)  

    if len(obstacles) == 0 or obstacles[-1].rect.y > 90:
        obstacle = Obstacle()
        obstacles.append(obstacle)

    for obstacle in obstacles[:]:
        obstacle.update(speed)
        obstacle.draw(win)
        if obstacle.check_off_screen():
            obstacles.remove(obstacle)

    player.update()
    player.draw(win)

    for obstacle in obstacles:
        if player.rect.colliderect(obstacle.rect):
            if obstacle.type == 3:
                score += 1
                obstacles.remove(obstacle)
            else:
                speed = 0
                player.stop = True
                print_End_text(win, Time) 
                running = False
                break

    pygame.display.update()
    clock.tick(FPS)

time.sleep(5)
pygame.quit()
