import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from sys import exit
from shot import Shot
def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}");
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    clock = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    Player.containers = (drawable, updatable)
    Asteroid.containers = (asteroids, drawable, updatable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, drawable, updatable)

    af = AsteroidField()
    player = Player(x, y)
    while(True):
        log_state()
        screen.fill("black")
        for dr in drawable:
            dr.draw(screen)
        for event in pygame.event.get():
            if event.type ==pygame.QUIT:
                return
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        updatable.update(dt)
        for ass in asteroids:
            if ass.collide_with(player):
                log_event("player_hit")
                print("Game over!")
                exit()
            for shot in shots:
                if ass.collide_with(shot):
                    log_event("asteroid_shot")
                    shot.kill()
                    ass.split()
        


if __name__ == "__main__":
    main()
