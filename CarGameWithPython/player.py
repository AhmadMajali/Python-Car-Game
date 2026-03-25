import pygame

class Player:
    def __init__(self, x, y, type):
        self.image = pygame.image.load(f'CarGameWithPython\cars\{type+1}.png')
        self.image = pygame.transform.scale(self.image, (45, 95))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.stop = False

    def update(self):
        if not self.stop:
            mouse_x = pygame.mouse.get_pos()[0]
            self.rect.left = mouse_x - self.rect.width // 2 

            if self.rect.left <= 45:
                self.rect.left = 45
            if self.rect.right >= 243:
                self.rect.right = 243

    def draw(self, win):
        win.blit(self.image, self.rect)
