import pygame
from player import Player
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state

def main():

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    pygame.init()
    print("Starting Asteroids...")

    clock = pygame.time.Clock()
    dt = 0.0

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    player_obj = Player(x, y)

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        player_obj.draw(screen)
        pygame.display.flip()

        dt = clock.tick(60) / 1000

main()