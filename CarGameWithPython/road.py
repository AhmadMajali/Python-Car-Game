import pygame

class Road:
    def __init__(self):
        self.image = pygame.image.load('CarGameWithPython\\road.jpg')
        self.image = pygame.transform.scale(self.image, (288 - 60, 512))
        self.move = True
        self.reset()

    def reset(self):
        self.x = 30
        self.y1 = 0
        self.y2 = -512 

    def update(self, speed):
        if self.move:
            self.y1 += speed
            self.y2 += speed
        if self.y1 >= 512: 
            self.y1 = -512
        if self.y2 >= 512: 
            self.y2 = -512

    def draw(self, win):
        win.blit(self.image, (self.x, self.y1))
        win.blit(self.image, (self.x, self.y2))
