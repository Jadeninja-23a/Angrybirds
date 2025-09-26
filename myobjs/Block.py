#imports
import pygame
from core.config import screen_height, screen_width, g
class Block:
    #initializing the block object 
    def __init__(self, type, position):
        self.type = type
        self.health = 100
        self.position = pygame.Vector2(position)
        #only implementing vertical falling of blocks therefor velocityY
        self.velocityY = 0
        #images will be an array of images all stages of damage of the block
        self.images = []
        for i in range(1,6):
            img = pygame.image.load("images/" + type +"block" + str(i) +".png").convert_alpha()
            img = pygame.transform.smoothscale(img,(screen_width*0.045, screen_width*0.045 ))
            self.images.append(img)
        #self.image will contain the current image to be displayed 
        self.image = self.images[0]
        #Rect, is block alive 
        self.rect = self.image.get_rect(center = self.position)
        self.alive = True
        #TargetY is where the block is supposed to be
        self.targetY = position[1]
        #checking wether block was hit by the bullet so the same block doesnt get hit twice by the bullet 
        self.hitbybullet = False
        
    def take_damage(self, amount, game):
        #decreasing health by amount of damage
        self.health -= amount
        #destroying the block if health dropped below 0
        if self.health <= 0:
            self.destroy(game)
            return True
        return False
    
    def destroy(self, game):
        #destroying the block and play block destroyed sound according to block type 
        self.alive = False
        game.audio.play_sfx("audio/" + self.type + "blockdie.mp3")
        
        
    def updatePosition(self, game):
        self.rect = self.image.get_rect(center = self.position)
        #if targetY is not equal to y cordinate of the position make the object fall
        #Added fall damage and returning wether the block got destroyed because of the damage or not
        if(self.targetY > self.position[1]):
            self.velocityY += g*1/60
            self.position[1] += self.velocityY*1/60
            lala = self.take_damage(self.velocityY*1/700, game)
            self.update()
            return lala 
        else:
            self.velocityY = 0
            self.position[1] = self.targetY
            return False
        
            
    def update(self):
        #updating the image of the block according to health of the block 
        if(self.health >= 95):
            self.image = self.images[0]
        elif (self.health >= 70):
            self.image = self.images[1]
        elif(self.health >= 45):
            self.image = self.images[2]
        elif(self.health >= 20):
            self.image = self.images[3]
        else:
            self.image = self.images[4]
        
    
    def draw(self, screen):
        #draw the block if its alive 
        if self.alive:
            screen.blit(self.image, self.rect)
            