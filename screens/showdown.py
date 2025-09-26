#imports
import pygame
import sys
from core.config import screen_height, screen_width, HOVER_SCALE, DARK_BROWN
from screens.Settings import SettingsMenu
from myobjs.Players import Player
from screens.gameScreen import gameScreen
class Showdown:
    #initializing the class 
    def __init__(self, screen, game):
        #setting screen game font 
        self.screen = screen
        self.game = game
        self.track = "audio/showdownmusic.mp3"
        
        self.font = pygame.font.Font("fonts/angrybirds-regular.ttf",100)
        self.textbox1_active = False
        self.textbox2_active = False
        
        #back button and image 
        self.back_button_img = pygame.image.load("images/Back.png").convert_alpha()
        self.back_button_img = pygame.transform.smoothscale(self.back_button_img, (screen_width*0.1, screen_height*0.1))
        self.back_button_rect = pygame.Rect(screen_width*0.1, screen_height*0.8, self.back_button_img.get_width(), self.back_button_img.get_height())        
        self.back_hovered = False
        
        #setting button and image
        self.setting = pygame.image.load("images/settings.png").convert_alpha()
        self.setting = pygame.transform.smoothscale(self.setting, (screen_width*0.1, screen_width*0.1))
        self.setting_rect = pygame.Rect(screen_width*0.9, screen_height*0.05,screen_width*0.1,screen_width*0.1)
        self.setting_hovered = False
        
        #play button and image 
        self.play_button_img = pygame.image.load("images/Play2.png").convert_alpha()
        self.play_button_img = pygame.transform.smoothscale(self.play_button_img, (screen_width*0.15, screen_height*0.15))
        self.play_button_rect = pygame.Rect(screen_width*0.78, screen_height*0.775, self.play_button_img.get_width() , self.play_button_img.get_height() )
        self.play_hovered = False
        
        #black and red bird image           
        self.black_img = pygame.image.load("images/Black.png").convert_alpha()
        self.red_img = pygame.image.load("images/Redshowdown.png").convert_alpha()
      
        #background image
        self.background = pygame.image.load("images/showdownBg.png").convert() 
        self.background = pygame.transform.scale(self.background, (screen_width, screen_height))
        
        #VS image 
        self.vs = pygame.image.load("images/VS.png").convert_alpha()
        self.vs = pygame.transform.smoothscale(self.vs, (screen_width*0.3, screen_height*0.3))
        
        #player 1 and player 2 text image 
        self.player1_img = pygame.image.load("images/Player1.png").convert_alpha()
        self.player2_img = pygame.image.load("images/Player2.png").convert_alpha()
        
        #textbox 1 and 2 image and rect 
        self.textbox1_img = pygame.image.load("images/textBox.png").convert_alpha()
        self.textbox1_img = pygame.transform.smoothscale(self.textbox1_img, (screen_width*0.3, screen_height*0.15))
        self.textbox2_img = pygame.transform.smoothscale(self.textbox1_img, (screen_width*0.3, screen_height*0.15))
        self.textbox1_rect = pygame.Rect(screen_width*0.08, screen_height*0.3, self.textbox1_img.get_width(), self.textbox1_img.get_height())
        self.textbox2_rect = pygame.Rect(screen_width*0.61, screen_height*0.3, self.textbox2_img.get_width(), self.textbox2_img.get_height())
        
        #player 1 and 2 name 
        self.player1_name = self.game.player1.name
        self.player2_name = self.game.player2.name       
        
        #rendering player 1's name 
        self.text1_surface = self.font.render(self.player1_name, True,DARK_BROWN)
        self.text1_rect = self.text1_surface.get_rect(center = self.textbox1_rect.center)

        #rendering player 2's name 
        self.text2_surface = self.font.render(self.player2_name, True,DARK_BROWN)
        self.text2_rect = self.text2_surface.get_rect(center = self.textbox2_rect.center)
        
        pygame.key.set_repeat(300, 30)
        #to allow holding down keys to give multiple inputs with 30 ms gap after holding it down for 300ms

    #handle events 
    def handle_events(self):
        
        for event in pygame.event.get():
            #quit game event
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LCTRL] and keys[pygame.K_w]:
                pygame.quit()
                sys.exit()
            
            # check which text box is active and update the text accordingly 
            if event.type == pygame.KEYDOWN:
                if self.textbox1_active:
                    if event.key == pygame.K_BACKSPACE:
                        self.player1_name = self.player1_name[:-1]
                    else:
                        if(self.text1_rect.width < self.textbox1_rect.width - 110):
                            self.player1_name += event.unicode
                elif self.textbox2_active:
                    if event.key == pygame.K_BACKSPACE:
                        self.player2_name = self.player2_name[:-1]
                    else:
                        if(self.text2_rect.width < self.textbox2_rect.width - 110):
                            self.player2_name += event.unicode

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    #check wether buttons are pressed and do event accordingly 
                    if self.setting_rect.collidepoint(event.pos):
                        self.game.audio.play_sfx()
                        self.game.push_Screen(SettingsMenu(self.game, self.screen))
                    elif self.play_button_rect.collidepoint(event.pos):
                        self.game.audio.play_sfx()
                        self.game.player1.name = self.player1_name
                        self.game.player2.name = self.player2_name
                        self.game.push_Screen(gameScreen(self.screen, self.game)) 
                    elif self.back_button_rect.collidepoint(event.pos):
                        self.game.audio.play_sfx()
                        self.game.pop_Screen()
                    #change which textbox is active 
                    elif self.textbox1_rect.collidepoint(event.pos):
                        self.textbox1_active = True
                        self.textbox2_active = False
                    elif self.textbox2_rect.collidepoint(event.pos):
                        self.textbox2_active = True
                        self.textbox1_active = False
                    else:
                        self.textbox1_active = False
                        self.textbox2_active = False 
                    
        #check which button is being hovered and update 
        mouse_pos = pygame.mouse.get_pos() 
        self.back_hovered = self.back_button_rect.collidepoint(mouse_pos)
        self.play_hovered = self.play_button_rect.collidepoint(mouse_pos)
        self.setting_hovered = self.setting_rect.collidepoint(mouse_pos)
        
    def draw(self):
        self.screen.fill((0,0,0))
        self.screen.blit(self.background, (0,0))
        
        #red
        self.screen.blit(self.red_img, (screen_width*0.2, screen_height*0.6))
        #black
        self.screen.blit(self.black_img, (screen_width*0.7, screen_height*0.6))
        
        #player1
        self.screen.blit(self.player1_img, (screen_width*0.1, screen_height*0.15))
        #player2
        self.screen.blit(self.player2_img, (screen_width*0.7, screen_height*0.15))
        #textbox1
        self.screen.blit(self.textbox1_img, self.textbox1_rect)
        self.text1_surface = self.font.render(self.player1_name, True,DARK_BROWN)
        self.text1_rect = self.text1_surface.get_rect(center = self.textbox1_rect.center)
        self.screen.blit(self.text1_surface, self.text1_rect)
        #textbox2
        self.screen.blit(self.textbox2_img, self.textbox2_rect)
        self.text2_surface = self.font.render(self.player2_name, True,DARK_BROWN)
        self.text2_rect = self.text2_surface.get_rect(center = self.textbox2_rect.center)
        self.screen.blit(self.text2_surface, self.text2_rect)
        #VS
        self.screen.blit(self.vs, (screen_width/2 - self.vs.get_width()/2, screen_height*0.4))
        
        
        #Play
        if(self.play_hovered):
            scaled_button = pygame.transform.smoothscale(self.play_button_img, (self.play_button_rect.width*HOVER_SCALE, self.play_button_rect.height*HOVER_SCALE))
            scaled_pos = self.play_button_rect.move((-scaled_button.get_width() + self.play_button_rect.width) // 2,(-scaled_button.get_height() + self.play_button_rect.height) // 2)
            self.screen.blit(scaled_button, scaled_pos)
            
        else:
            self.screen.blit(self.play_button_img, self.play_button_rect)
        #Back
        if(self.back_hovered):
            scaled_button = pygame.transform.smoothscale(self.back_button_img, (self.back_button_rect.width*HOVER_SCALE, self.back_button_rect.height*HOVER_SCALE))
            scaled_pos = self.back_button_rect.move((-scaled_button.get_width() + self.back_button_rect.width) // 2,(-scaled_button.get_height() + self.back_button_rect.height)//2)
            self.screen.blit(scaled_button, scaled_pos)
            
        else:
            self.screen.blit(self.back_button_img, self.back_button_rect)
        #Setting
        if(self.setting_hovered):
            scaled_setting = pygame.transform.smoothscale(self.setting,( int(self.setting_rect.width*HOVER_SCALE), int(self.setting_rect.height*HOVER_SCALE)))
            scaled_pos = self.setting_rect.move((-scaled_setting.get_width() + self.setting_rect.width) // 2,(-scaled_setting.get_height() + self.setting_rect.height) // 2  )
        
            self.screen.blit(scaled_setting, scaled_pos)
        else:
            self.screen.blit(self.setting, self.setting_rect)
        