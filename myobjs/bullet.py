#imports
import math
import pygame
from core.config import screen_height, screen_width
class Bullet():
    def __init__(self, position, direction):
        #initializing the image , the rect and the velocity (depending on the direction)
        self.image = pygame.image.load("images/bullet.png").convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, ((screen_width*0.01, (self.image.get_height()* screen_width*0.01)/ self.image.get_width())))
        self.image = pygame.transform.rotate(self.image, math.degrees(math.atan2(direction[0], direction[1])) - 180)
        self.rect = self.image.get_rect(center=position)
        self.velocity = direction * 50  # fast bullet

    def update(self):
        #update position according to velocity 
        self.rect.x += self.velocity.x
        self.rect.y += self.velocity.y
        

    def draw(self, screen):
        #draw the bullet 
        screen.blit(self.image, self.rect)