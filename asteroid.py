import circleshape
import pygame
import constants
from logger import log_event
import random

class Asteroid(circleshape.CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
    
    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            a = self.velocity.rotate(angle)
            b = self.velocity.rotate(-angle)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            new_asteroid_a = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_a.velocity = a * 1.2
            new_asteroid_b = Asteroid(self.position.x, self.position.y, new_radius)
            new_asteroid_b.velocity = b * 1.2



