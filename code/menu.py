import pygame
from code.settings import GREEN, WHITE

class Menu:
    def __init__(self, window):
        self.window = window
        self.font = pygame.font.SysFont("Arial", 40)

        # Carregar imagem de fundo
        self.background = pygame.image.load("assets/background.png").convert()
        self.background = pygame.transform.scale(
            self.background, 
            (self.window.get_width(), self.window.get_height())
        )

    def run(self):
        clock = pygame.time.Clock()
        button_rect = pygame.Rect(300, 200, 200, 60)

        running = True
        while running:
            self.window.blit(self.background, (0, 0))

            # Texto
            title = self.font.render("Jump Cat", True, WHITE)
            title2 = self.font.render("(Tecla espaço para pular)", True, WHITE)
            self.window.blit(title, (320, 50))
            self.window.blit(title2, (190, 150))

            # Botão iniciar
            pygame.draw.rect(self.window, GREEN, button_rect)
            text = self.font.render("Iniciar", True, WHITE)
            self.window.blit(text, (button_rect.x + 40, button_rect.y + 10))

            pygame.display.flip()

            # Eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "sair"
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if button_rect.collidepoint(event.pos):
                        return "jogar"

            clock.tick(30)
