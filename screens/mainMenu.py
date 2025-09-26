#imports
import pygame, sys
from core.config import screen_height, screen_width, HOVER_SCALE, CLOCK
from screens.Settings import SettingsMenu
from screens.showdown import Showdown
from screens.leaderBoardScreen import LeaderboardScreen

class MainMenu:
    #initializing menu
    def __init__(self, screen, game):
        self.screen = screen
        self.game = game
        #load backround image 
        self.background = pygame.image.load("images/LoadingScreen.png").convert()
        self.background = pygame.transform.scale(self.background, (screen_width, screen_height))
        
        #play button and image 
        self.play_button = pygame.image.load("images/Play2.png").convert_alpha()
        self.play_button = pygame.transform.smoothscale(self.play_button, (screen_width*0.15, screen_height*0.15))
        self.button_rect = pygame.Rect(screen_width//2 -screen_width*0.075, int(screen_height*0.81), screen_width*0.15, screen_height*0.15)
        
        #setting button and image 
        self.setting = pygame.image.load("images/settings.png").convert_alpha()
        self.setting = pygame.transform.smoothscale(self.setting, (screen_width*0.1, screen_width*0.1))
        self.setting_rect = pygame.Rect(screen_width*0.9, screen_height*0.05,screen_width*0.1,screen_width*0.1)
        
        #leaderboard button and image 
        self.leaderboard_img = pygame.image.load("images/LeaderBoard.png").convert_alpha()
        self.leaderboard_img = pygame.transform.smoothscale(self.leaderboard_img,(screen_width*0.1, (self.leaderboard_img.get_height()* screen_width*0.1)/ self.leaderboard_img.get_width()))
        self.leaderboard_rect = self.leaderboard_img.get_rect(center= (screen_width*0.1, screen_height*0.05))
        
        #audio
        self.track = "audio/MainBackground.mp3"
        
        
    #draw all the elements 
    def draw(self):
        self.screen.fill((0,0,0))
        self.screen.blit(self.background, (0,0))
            
        mouse_pos = pygame.mouse.get_pos()
        #check for hovering and enlarge buttons
        if self.button_rect.collidepoint(mouse_pos):
            self.draw_hovered_button()
        else:
            self.screen.blit(self.play_button, self.button_rect)

        if self.setting_rect.collidepoint(mouse_pos):
            self.draw_hovered_setting()
        else:
            self.screen.blit(self.setting, self.setting_rect)
        if self.leaderboard_rect.collidepoint(mouse_pos):
            self.draw_hovered_leaderboard()
        else:
            self.screen.blit(self.leaderboard_img, self.leaderboard_rect)
        
    #handle user events 
    def handle_events(self):
        for event in pygame.event.get():
            # quit game 
            if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LCTRL] and keys[pygame.K_w]:
                pygame.quit()
                sys.exit()
            # check if any of the buttons are pressed and do event
            if pygame.MOUSEBUTTONDOWN == event.type and event.button == 1:
                if self.button_rect.collidepoint(pygame.mouse.get_pos()):
                    self.game.audio.play_sfx()
                    self.game.push_Screen(Showdown(self.screen, self.game))
                elif self.setting_rect.collidepoint(pygame.mouse.get_pos()):
                    self.game.audio.play_sfx()
                    self.game.push_Screen(SettingsMenu( self.game, self.screen))
                elif self.leaderboard_rect.collidepoint(pygame.mouse.get_pos()):
                    self.game.audio.play_sfx()
                    self.game.push_Screen(LeaderboardScreen(self.game, self.screen))
                
    #draw the enlarged hovered play button 
    def draw_hovered_button(self):
        scaled_button = pygame.transform.smoothscale(self.play_button,( int(self.button_rect.width*HOVER_SCALE), int(self.button_rect.height*HOVER_SCALE)))
        scaled_pos = self.button_rect.move((-scaled_button.get_width() + self.button_rect.width) // 2,(-scaled_button.get_height() + self.button_rect.height) // 2  )
    
        self.screen.blit(scaled_button, scaled_pos)
        
    #draw the enlarged setting button
    def draw_hovered_setting(self):
        scaled_setting = pygame.transform.smoothscale(self.setting,( int(self.setting_rect.width*HOVER_SCALE), int(self.setting_rect.height*HOVER_SCALE)))
        scaled_pos = self.setting_rect.move((-scaled_setting.get_width() + self.setting_rect.width) // 2,(-scaled_setting.get_height() + self.setting_rect.height) // 2  )
        
        self.screen.blit(scaled_setting, scaled_pos)
        
    #draw the enlarged leaderboard button 
    def draw_hovered_leaderboard(self):
        scaled_leaderboard = pygame.transform.smoothscale(self.leaderboard_img,( int(self.leaderboard_img.width*HOVER_SCALE), int(self.leaderboard_img.height*HOVER_SCALE)))
        scaled_pos = self.leaderboard_rect.move((-scaled_leaderboard.get_width() + self.leaderboard_rect.width) // 2,(-scaled_leaderboard.get_height() + self.leaderboard_rect.height) // 2  )
        
        self.screen.blit(scaled_leaderboard, scaled_pos)
        
        
                
    