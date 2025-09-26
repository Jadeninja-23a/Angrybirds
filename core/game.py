#imports 
import pygame, sys
from core.config import screen_height, screen_width, CLOCK
from screens.LoadingScreen import LoadingScreen
from screens.mainMenu import MainMenu
from AudioManager import AudioManager
from myobjs.Players import Player
from myobjs.birds import bird
from myobjs.Block import Block
from leaderBoard import Leaderboard
class Game:
    def __init__(self):
        #set a screen for the game 
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        #setting a screen stack which depends on which part of the game you are in Screen classes 
        self.screen_stack = [MainMenu(self.screen, self)]
        #setting up aduio leaderboard the players type of blocks and type of birds
        self.audio = AudioManager()
        self.leaderBoard = Leaderboard()
        self.blocks = [Block("stone",(-screen_width, -screen_height)),Block("wood",(-screen_width, -screen_height)),Block("ice",(-screen_width, -screen_height))]
        self.player1 = Player("Player 1", True)
        self.player2 = Player("Player 2", False)
        #storing all the birds that can be added to the player 1 and player 2 respectively (diff because of the image flip)
        self.birdsp1 = {0: bird("red",(-screen_width, -screen_height),True ),1: bird("blue",(-screen_width, -screen_height),True ), 2: bird("yellow",(-screen_width, -screen_height),True ), 3: bird("black",(-screen_width, -screen_height),True )}
        self.birdsp2 = {0: bird("red",(-screen_width, -screen_height),False ),1: bird("blue",(-screen_width, -screen_height),False ), 2: bird("yellow",(-screen_width, -screen_height),False ), 3: bird("black",(-screen_width, -screen_height),False )}
        
        
    def run(self):
        #run the loading screen
        LoadingScreen(self.screen).run()
        while True:
            #set current screen, show current screen and handle events of current screen only
            currrentScreen = self.screen_stack[-1]
            currrentScreen.draw()
            currrentScreen.handle_events()
            #play currentscreens music
            self.audio.play_music(currrentScreen.track)
            pygame.display.flip()
            #60 fps 
            CLOCK.tick(60)
        
        
    def quit(self):
        #quit the game and exit 
        pygame.quit()
        sys.exit()
        
    def restart(self):
        #start a new game without exiting 
        self.screen_stack = [MainMenu(self.screen, self)]
        self.blocks = [Block("stone",(-screen_width, -screen_height)),Block("wood",(-screen_width, -screen_height)),Block("ice",(-screen_width, -screen_height))]
        self.player1 = Player("Player 1", True)
        self.player2 = Player("Player 2", False)
        self.birdsp1 = {0: bird("red",(-screen_width, -screen_height),True ),1: bird("blue",(-screen_width, -screen_height),True ), 2: bird("yellow",(-screen_width, -screen_height),True ), 3: bird("black",(-screen_width, -screen_height),True )}
        self.birdsp2 = {0: bird("red",(-screen_width, -screen_height),False ),1: bird("blue",(-screen_width, -screen_height),False ), 2: bird("yellow",(-screen_width, -screen_height),False ), 3: bird("black",(-screen_width, -screen_height),False )}
       
    
    def push_Screen(self, screen):
        #add a new screen to stack
        self.screen_stack.append(screen)
        
        
    def pop_Screen(self):
        #remove the current screen only if there is more than 1 screen
        if(len(self.screen_stack) > 1):
            self.screen_stack.pop()
        