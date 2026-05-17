import pygame, random, time
from code.settings import WHITE, BLUE
from code.player import Player
from code.obstacle import Obstacle

class Level:
    def __init__(self, window):
        self.window = window
        self.font = pygame.font.SysFont("Arial", 30)

        self.background = pygame.image.load("assets/background.png").convert()
        self.background = pygame.transform.scale(self.background, (800, 400))

    def run(self):
        player = Player()
        obstacles = []
        clock = pygame.time.Clock()
        running = True
        speed = 5
        last_spawn = 0
        start_time = time.time()

        while running:
            
            self.window.blit(self.background, (0, 0))

            keys = pygame.key.get_pressed()
            player.handle_input(keys)

            
            current_time = pygame.time.get_ticks()
            if current_time - last_spawn > 1500:  # a cada 1.5s
                obstacles.append(Obstacle(800, speed))
                last_spawn = current_time
                speed += 0.5  # aumenta dificuldade

            # Atualiza player
            player.update()
            player.draw(self.window)

            # Atualiza obstáculos
            for obs in obstacles[:]:
                obs.update()
                obs.draw(self.window)
                if obs.off_screen():
                    obstacles.remove(obs)

                # Colisão
                if player.rect.colliderect(obs.rect):
                    running = False

            # Mostrar tempo
            elapsed = round(time.time() - start_time, 1)
            text = self.font.render(f"Tempo: {elapsed}s", True, WHITE)
            self.window.blit(text, (10, 10))

            pygame.display.flip()

            # Eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

            clock.tick(60)

        # Tela de Game Over
        self.window.blit(self.background, (0, 0))
        text = self.font.render(f"Game Over! Tempo: {elapsed}s", True, WHITE)
        self.window.blit(text, (200, 200))
        pygame.display.flip()
        pygame.time.delay(2000)
