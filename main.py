import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
import player
import asteroid
import asteroidfield
from logger import log_event
import circleshape
import sys
import shot

def main():
    pygame.init() 
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    clock = pygame.time.Clock()
    dt = 0
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable, )
    shot.Shot.containers = (shots, updatable, drawable)
    my_player = player.Player(x = SCREEN_WIDTH / 2, y = SCREEN_HEIGHT / 2)
    my_asteroidfield = asteroidfield.AsteroidField()


    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)    
        for asteroid1 in asteroids:
            if asteroid1.collides_with(my_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for shots1 in shots:
            for asteroid1 in asteroids:
                if shots1.collides_with(asteroid1):
                    log_event("asteroid_shot")
                    shots1.kill()
                    asteroid1.split()
        screen.fill("black")
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) /1000
if __name__ == "__main__":
    main()
