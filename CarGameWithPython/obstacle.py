import pygame
import random

lan_pos = [50, 95, 142, 190]

class Obstacle:
    def __init__(self):
        self.type = random.choices([1, 2, 3], weights=[4, 2, 2], k=1)[0] 
        if self.type == 1:
            ctype = random.randint(2, 4)
            self.image = pygame.image.load(f'CarGameWithPython\cars\{ctype}.png')
            self.image = pygame.transform.scale(self.image, (43, 93))
        elif self.type == 2:
            self.image = pygame.image.load('CarGameWithPython\\roadblock.png')
            self.image = pygame.transform.scale(self.image, (50, 25))
        elif self.type == 3:
            self.image = pygame.image.load('CarGameWithPython\download.png')
            self.image = pygame.transform.scale(self.image, (40, 40))

        self.rect = self.image.get_rect()
        self.rect.x = random.choice(lan_pos)
        self.rect.y = -100
    
    def update(self, speed):
        self.rect.y += speed

    def draw(self, win):
        win.blit(self.image, self.rect)

    def check_off_screen(self):
        return self.rect.y >= 512
