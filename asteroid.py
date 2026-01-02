from constants import *
from circleshape import CircleShape
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self,x, y, radius):
        super().__init__(x,y,radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen,"white",self.position,self.radius,LINE_WIDTH)
    
    def update(self,dt):
        self.position+=self.velocity*dt

    def split(self):
        self.kill()
        if self.radius>ASTEROID_MIN_RADIUS:
            log_event("asteroid_split")
            angle=random.uniform(20,50)
            left_direction=self.velocity.rotate(angle)
            right_direction=self.velocity.rotate(-2*angle)
            Asteroid(self.position[0],self.position[1],self.radius-ASTEROID_MIN_RADIUS).velocity=left_direction*1.2
            Asteroid(self.position[0],self.position[1],self.radius-ASTEROID_MIN_RADIUS).velocity=right_direction*1.2