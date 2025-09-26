#imports for the class
import pygame
from core.config import g,screen_height, screen_width
import math

class bird:
    #initializing the bird object 
    def __init__(self, type, position, isP1):
        #setting type of bird (red blue, black, yellow)
        self.type = type
        #setting position and velocity
        self.position = position
        self.velocity = [0, 0]
        #loading and scaling the image according to type (image files have been stored that way)
        self.image = pygame.image.load("images/" + type + "bird.png").convert_alpha()
        self.image = pygame.transform.smoothscale(self.image,(screen_width*0.03, (self.image.get_height()* screen_width*0.03)/ self.image.get_width()))
        #checking if its player 1 or player 2 and flipping the image if its player 2
        if(not isP1):
            self.image = pygame.transform.flip(self.image, True, False)
        #setting the bird rectangle
        self.Rect = self.image.get_rect(center=self.position)
        #did the bird launch yet, is it rolling on the ground, what is the angle and angular velocity of the bird 
        self.launched = False
        self.rolling = False
        self.angle = 0
        self.angularVelocity = 0
        
    def update(self, dt):
        #apply physics to the bird only if its launched 
        if(self.launched):
            if(not self.rolling):
                self.velocity[1] += g*dt
                #if its not rolling its in air so only gravity 
            else:
                #applying rolling without slipping condition
                self.angularVelocity = self.velocity[0]/(self.Rect.y - self.position[1])
            #update the angle, postion and Rect 
            self.angle += self.angularVelocity *dt
            self.Rect = self.Rect.move(self.velocity * dt )
            self.position += self.velocity*dt
            
        
    def draw(self, screen):
        #Draw the bird image at the right position andd angular position
        img = pygame.transform.rotate(self.image, math.degrees(self.angle))
        self.Rect = img.get_rect(center=(self.position))
        screen.blit(img, self.Rect)
            
        
    
    def apply_impulse(self, impulse):
        #changes direction of velocity (assumes mass = 1)
        self.velocity += impulse
    