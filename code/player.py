import pygame
from code.settings import GRAVITY, JUMP_FORCE

GROUND_Y = 370 

class Player:
    def __init__(self):
        self.image = pygame.image.load("assets/cat.png").convert_alpha()
        self.image = pygame.transform.scale(self.image, (40, 60))  
        self.rect = self.image.get_rect()
        self.rect.x = 100
        self.rect.bottom = GROUND_Y
        self.velocity_y = 0

    def handle_input(self, keys):
        if keys[pygame.K_SPACE] and self.rect.bottom >= GROUND_Y:
            self.velocity_y = JUMP_FORCE

    def update(self):
        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y

        if self.rect.bottom >= GROUND_Y:  
            self.rect.bottom = GROUND_Y
            self.velocity_y = 0

    def draw(self, window):
        window.blit(self.image, self.rect)
