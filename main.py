import pygame
from constants import *
from asteroid import *
from player import *
from circleshape import *
from logger import log_state
from asteroidfield import *



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


    # Initialize pygame and create a new screen
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    # create a game clock
    gametick = pygame.time.Clock()
    dt = 0

    #create groups for objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()

    #add Player Class to both groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)

    # player object initialize
    triangle = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()


    #main gameloop
    while True:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
       
        dt = gametick.tick(60)/1000
       
        screen.fill("black")

        updatable.update(dt)
        
        for items in drawable:
            items.draw(screen)

        pygame.display.flip()
        

if __name__ == "__main__":
    main()