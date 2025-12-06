import pygame
import random
from utils import resource_path


pygame.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
GRAVITY = 0.5
JUMP_FORCE = -8

class Bird:
    def __init__(self):
        image = pygame.image.load(resource_path("assets/bird.png")).convert_alpha()
        self.image = pygame.transform.scale(image, (34, 24))
        self.rect = self.image.get_rect(center=(80, 300))
        self.velocity = 0

    def update(self):
        self.velocity += GRAVITY
        self.rect.y += self.velocity

        if self.rect.y > SCREEN_HEIGHT:
            return True  # caiu = game over
        return False

    def jump(self):
        self.velocity = JUMP_FORCE


class Pipe:
    def __init__(self):
        image = pygame.image.load(resource_path("assets/pipe.png")).convert_alpha()
        self.image = pygame.transform.scale(image, (52, 320)) 
        self.gap = 150
        self.x = 400
        self.height = random.randint(100, 400)
        self.speed = 3

        self.rect_bottom = self.image.get_rect(topleft=(self.x, self.height))

        top_y = self.height - self.gap - self.image.get_height()
        self.rect_top = self.image.get_rect(topleft=(self.x, top_y))

    def update(self):
        self.x -= self.speed
        self.rect_bottom.x = self.x
        self.rect_top.x = self.x

        if self.x < -60:
            return True
        return False

    def draw(self, screen):
        screen.blit(self.image, self.rect_bottom)
        screen.blit(pygame.transform.flip(self.image, False, True), self.rect_top)


def game_loop(screen):
    clock = pygame.time.Clock()
    bird = Bird()
    pipes = []
    score = 0
    font = pygame.font.SysFont("Arial", 24)

    # Carregar e redimensionar fundo
    background = pygame.image.load(resource_path("assets/background.jpg")).convert()
    background = pygame.transform.scale(background, (400, 600))

    SPAWN_PIPE = pygame.USEREVENT
    pygame.time.set_timer(SPAWN_PIPE, 1500)

    running = True
    while running:
        screen.blit(background, (0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    bird.jump()

            if event.type == SPAWN_PIPE:
                pipes.append(Pipe())

        if bird.update():
            return True

        screen.blit(bird.image, bird.rect)

        for pipe in pipes[:]:
            pipe.draw(screen)
            if pipe.update():
                pipes.remove(pipe)
                score += 1

            if bird.rect.colliderect(pipe.rect_bottom) or bird.rect.colliderect(pipe.rect_top):
                return True

            bottom_rect = pygame.Rect(pipe.x, pipe.height, 52, 600)
            top_rect = pygame.Rect(pipe.x, pipe.height - pipe.gap - 600, 52, 600)

            if bird.rect.colliderect(bottom_rect) or bird.rect.colliderect(top_rect):
                return True

        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))

        pygame.display.update()
        clock.tick(60)
