#import
import pygame, sys
import random 
from core.config import DARK_BROWN, SUNSET_ORANGE, screen_height, screen_width, CLOCK

class LoadingScreen:
    #initialize class 
    def __init__(self, screen):
        self.screen = screen
        #load background 
        self.background = pygame.image.load("images/LoadingScreen.png").convert()
        self.background = pygame.transform.scale(self.background, (screen_width, screen_height))
        self.lbpercentage = 0
        
    def run(self):
        bar_width = max(screen_width*0.6, 500)
        bar_height = max(screen_height*0.04, 50)
        #play loading animation 
        while self.lbpercentage < 1:
            #randomly increasing the loading every time 
            self.lbpercentage += random.randint(1,100) * 0.0001
            self.lbpercentage = min(self.lbpercentage, 1)
            
            self.screen.fill((0,0,0))
            self.screen.blit(self.background, (0,0))
            
            #drawing the loading bar
            pygame.draw.rect(self.screen, DARK_BROWN, (screen_width/2 - bar_width/2, screen_height*0.87, bar_width, bar_height))
            pygame.draw.rect(self.screen, SUNSET_ORANGE, (screen_width/2 - bar_width/2, screen_height*0.87, bar_width * self.lbpercentage, bar_height))
            
            pygame.display.flip()
            self.handle_events()
            CLOCK.tick(60)

        #check for quit and quit 
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LCTRL] and keys[pygame.K_w]:
                pygame.quit()
                sys.exit()
                    