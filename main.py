import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from asteroidfield import *
import sys
from shot import *

def main():
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots,updatable,drawable)
    Asteroid.containers = (asteroids,updatable,drawable)
    Player.containers =(updatable,drawable)
    AsteroidField.containers = (updatable)
    AF = AsteroidField()
    player1 = Player(SCREEN_WIDTH/2,SCREEN_HEIGHT/2)
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(F"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0.0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    

    while True:
        log_state()
        for event in pygame.event.get():
            pass
        updatable.update(dt)
        for ast in asteroids:
            if ast.collides_with(player1):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for sh in shots:
                if sh.collides_with(ast):
                    log_event("asteroid_shot")
                    sh.kill()
                    ast.split()
                


        screen.fill("black")

        for draw in drawable:
            draw.draw(screen)

        
        
        dt = clock.tick(60) / 1000
        
        pygame.display.flip()
        
        #print(dt)

    

if __name__ == "__main__":
    main()
