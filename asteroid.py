from circleshape import *
from constants import *
from logger import log_event
import random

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
        else:
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            new_velocity_one = self.velocity.rotate(angle)
            new_velocity_two = self.velocity.rotate(-angle)
            child_radius = self.radius - ASTEROID_MIN_RADIUS
            
            child_one = Asteroid(self.position.x, self.position.y, child_radius)
            child_two = Asteroid(self.position.x, self.position.y, child_radius)
            child_one.velocity = new_velocity_one * 1.2
            child_two.velocity = new_velocity_two * 1.2

