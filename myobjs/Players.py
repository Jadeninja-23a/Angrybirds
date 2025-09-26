#imports
import pygame
from myobjs.birds import bird
from core.config import screen_height, screen_width
from myobjs.Slingshot import Slingshot
import random
from myobjs.Block import Block
class Player:
    def __init__(self, name, isP1):
        #initializing all the variable in the player 
        self.name = name
        self.structure = [[0,0,0,0],[0,0,0,0]]
        self.score = 0
        self.turnsPlayed = 0
        self.damageDone = 0
        self.blocksDestroyed = 0
        self.isP1 = isP1
        #Ability can only be used once per match and checking wether it was used or not 
        self.ability = True
        #setting up the anchor according which player it is (orientation etc)
        if(isP1):
            self.sling = Slingshot((screen_width*0.35, screen_height * 0.78))
        else:
            self.sling = Slingshot((screen_width*0.65, screen_height * 0.78))
            self.sling.anchor1 = self.sling.anchor + pygame.Vector2((self.sling.image.get_width()*0.85, self.sling.image.get_height()*0.18)) #adjust according to image
            self.sling.anchor2 = self.sling.anchor + pygame.Vector2((self.sling.image.get_width()*0.38, self.sling.image.get_height()*0.17))#adjust according to image 
            self.sling.image = pygame.transform.flip(self.sling.image, True, False)
        #setting up the players structure 
        for i in range(0,2):
            for j in range(0,4):
                self.structure[i][j] = Block(random.choice(["stone", "ice", "wood"]), (self.sling.anchor[0] - screen_width * 0.25 + i * screen_width*0.045 + screen_width*0.45 * int(not isP1), screen_height*0.91 - (j+1/2)*screen_width*0.045))
        #storing the current 3 birds the player has to choose from 
        self.birds = []
        #stores the bird rectangle(to check for click on the option of which bird to use)
        self.bird_choices_rect = [pygame.Rect(0,0,0,0), pygame.Rect(0,0,0,0), pygame.Rect(0,0,0,0)]
        #stores the images of the 3 birds the player can choose from 
        self.bird_images = [pygame.image.load("images/redbird.png").convert_alpha() , pygame.image.load("images/redbird.png").convert_alpha(), pygame.image.load("images/redbird.png").convert_alpha()]