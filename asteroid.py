import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        angle = random.uniform(20, 50)
        rv1 = self.velocity.rotate(angle) 
        rv2 = self.velocity.rotate(0 - angle)
        r = self.radius - ASTEROID_MIN_RADIUS
        as1 = Asteroid(self.position.x, self.position.y, r)
        as1.velocity = rv1 * 1.2
        as2 = Asteroid(self.position.x, self.position.y, r)
        as2.velocity = rv2 * 1.2