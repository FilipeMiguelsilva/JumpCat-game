import pygame

class Obstacle:
    def __init__(self, x, speed):
        self.image = pygame.image.load("assets/neorock.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 40))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = 340
        self.speed = speed

    def update(self):
        self.rect.x -= self.speed

    def draw(self, window):
        window.blit(self.image, self.rect)

    def off_screen(self):
        return self.rect.right < 0

