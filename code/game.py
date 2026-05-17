import pygame, sys
from code.menu import Menu
from code.level import Level

class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((800, 400))
        pygame.display.set_caption("Cat and rock")

    def run(self):
        running = True
        while running:
            menu = Menu(self.window)
            option = menu.run()

            if option == "jogar":
                level = Level(self.window)
                level.run()
            elif option == "sair":
                running = False

        pygame.quit()
        sys.exit()
