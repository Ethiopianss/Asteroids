from circleshape import CircleShape
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
from random import uniform
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "red", self.position , self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position +=  self.velocity * dt
    def split(self):
        self.kill()
        
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angel = uniform(20, 50)
        vec_1 = self.velocity.rotate(random_angel)
        vec_2 = self.velocity.rotate(-random_angel)
        small_radius = self.radius - ASTEROID_MIN_RADIUS
        one = Asteroid(self.position.x, self.position.y, small_radius)
        two = Asteroid(self.position.x, self.position.y, small_radius)
        one.velocity = vec_1 * 1.2
        two.velocity = vec_2 * 1.2



