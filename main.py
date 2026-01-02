from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
import pygame


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt=0
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    updatable,drawable=pygame.sprite.Group(),pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    Asteroid.containers=(updatable,drawable,asteroids)
    Player.containers=(updatable,drawable)
    AsteroidField.containers=(updatable)
    asteroid_field=AsteroidField()
    player=Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for object in updatable: object.update(dt)
        for object in drawable: object.draw(screen)
        pygame.display.flip()
        dt=clock.tick(60)/1000

if __name__ == "__main__":
    main()
 