import pygame
from menu import main_menu
from game import game_loop
import sys, os

pygame.init()

screen = pygame.display.set_mode((400, 600))
pygame.display.set_caption("Flappy Demo")

while True:
    main_menu()
    game_loop(screen)
