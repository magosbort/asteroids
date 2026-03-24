import sys

import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    Player.containers = (updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        updatable.update(dt)

        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        # remove any shots off-screen
        for shot in shots:
            if shot.position.x < -20:
                shot.kill()
            elif shot.position.x > 1300:
                shot.kill()
            elif shot.position.y < -20:
                shot.kill()
            elif shot.position.y > 740:
                shot.kill()
            else:
                pass

        #remove any asteroids off-screen
        for asteroid in asteroids:
            if asteroid.position.x < -100:
                asteroid.kill()
            elif asteroid.position.x > 1480:
                asteroid.kill()
            elif asteroid.position.y < -100:
                asteroid.kill()
            elif asteroid.position.y > 820:
                asteroid.kill()
            else:
                pass

        screen.fill("black")

        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        # limit the framerate to 144 FPS
        dt = clock.tick(144) / 1000


if __name__ == "__main__":
    main()
