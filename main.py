import pygame, constants, circleshape, player
from logger import log_state



def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")


    # Initialize pygame and create a new screen
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))

    # create a game clock
    gametick = pygame.time.Clock()
    dt = 0

    # player object initialize
    triangle = player.Player(constants.SCREEN_WIDTH / 2, constants.SCREEN_HEIGHT / 2)


    #main gameloop
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        dt = gametick.tick(60)/1000
        print(dt)
        triangle.update(dt)
        screen.fill("black")
        triangle.draw(screen)
        pygame.display.flip()
        

if __name__ == "__main__":
    main()