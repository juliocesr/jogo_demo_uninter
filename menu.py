import pygame
import sys

pygame.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Demo - Menu")

font = pygame.font.SysFont("Arial", 32)
small_font = pygame.font.SysFont("Arial", 20)

def draw_text(text, font, color, x, y):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))

def main_menu():
    while True:
        screen.fill((0, 150, 250))

        draw_text("FLAPPY DEMO", font, (255, 255, 255), 90, 150)
        draw_text("Pressione ENTER para jogar", small_font, (255, 255, 0), 80, 300)

        # Comandos obrigatórios no menu:
        draw_text("COMANDOS:", small_font, (255, 255, 255), 10, 500)
        draw_text("SPACE - Pular", small_font, (255, 255, 255), 10, 530)
        draw_text("ESC - Sair", small_font, (255, 255, 255), 10, 560)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return  
                if event.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()

        pygame.display.update()
