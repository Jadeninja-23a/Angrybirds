#imports 
import pygame
import sys
from core.config import screen_height, screen_width,HOVER_SCALE,DARK_BROWN

class SettingsMenu:
    #initialize the class
    def __init__(self, game, screen):
        self.game = game
        self.screen = screen
        #set default volume    
        self.music_volume = self.game.audio.volume
        self.sfx_volume = self.game.audio.sfx_volume
        
        #font 
        self.font = pygame.font.Font("fonts/angrybirds-regular.ttf", 48)

        #popup screen
        self.popup_rect = pygame.Rect(
            screen.get_width() * 0.2,
            screen.get_height() * 0.25,
            screen.get_width() * 0.6,
            screen.get_height() * 0.5
        )
        
        #setting title image 
        self.settings_img = pygame.image.load("images/settingsletter.png").convert_alpha()
        self.settings_img = pygame.transform.smoothscale(self.settings_img, (screen_width*0.2, screen_height*0.2))
        
        #track is the previous screens track
        self.track = self.game.screen_stack[-1].track
        
        #music title image 
        self.music_img = pygame.image.load("images/music.png").convert_alpha()
        self.music_img = pygame.transform.smoothscale(self.music_img, (screen_width*0.1, screen_height*0.05))
        
        #SFX title image
        self.SFX_img = pygame.image.load("images/SFX.png").convert_alpha()
        self.SFX_img = pygame.transform.smoothscale(self.SFX_img, (screen_width*0.1, screen_height*0.1))
        
        #sliders for setting volume of music and sfx 
        self.music_slider = pygame.Rect(screen_width/2 - screen_width*0.1, self.popup_rect.y + screen_height*0.13, screen_width*0.3, screen_height * 0.03)
        self.sfx_slider = pygame.Rect(screen_width/2 - screen_width*0.1, self.popup_rect.y + screen_height*0.23, screen_width*0.3, screen_height * 0.03)

        #back image 
        self.back_button_img = pygame.image.load("images/Back.png").convert_alpha()
        self.back_button_img = pygame.transform.smoothscale(self.back_button_img, (screen_width*0.1 , screen_height*0.1 ))
        self.back_hovered = False
        
        # reset image (a button that resets music and sfx volume to default)
        self.reset_button_img = pygame.image.load("images/Reset.png").convert_alpha()
        self.reset_button_img = pygame.transform.smoothscale(self.reset_button_img, (screen_width*0.1, screen_height*0.1))
        self.reset_hovered = False
        
        #buttons 
        self.back_button = pygame.Rect(self.popup_rect.x + screen_width*0.08, self.popup_rect.bottom - screen_height*0.18, self.back_button_img.get_width(), self.back_button_img.get_height())
        self.reset_button = pygame.Rect(self.popup_rect.right - screen_width*0.18, self.popup_rect.bottom - screen_height*0.18, self.reset_button_img.get_width(), self.reset_button_img.get_height())

        #flags to check for dragging
        self.dragging_music = False
        self.dragging_sfx = False

    #handle events 
    def handle_events(self):
        #quit game 
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LCTRL] and keys[pygame.K_w]:
                pygame.quit()
                sys.exit()
            
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    #check for mouse down on dragging and activate dragging
                    if self.music_slider.collidepoint(event.pos):
                        self.dragging_music = True
                    elif self.sfx_slider.collidepoint(event.pos):
                        self.dragging_sfx = True
                    #check for button click and do event accordingly     
                    elif self.back_button.collidepoint(event.pos):
                        self.game.audio.play_sfx()
                        self.game.pop_Screen()
                    elif self.reset_button.collidepoint(event.pos):
                        self.game.audio.play_sfx()
                        self.game.audio.set_music_volume(0.5)
                        self.game.audio.set_sfx_volume(0.8)
                        self.music_volume = 0.5
                        self.sfx_volume = 0.8
            #if not holding down mouse do not drag
            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.dragging_music = False
                    self.dragging_sfx = False
            #dragging motion to set volume and music 
            elif event.type == pygame.MOUSEMOTION:
                if self.dragging_music:
                    self.update_volume(event.pos[0], 'music')
                elif self.dragging_sfx:
                    self.update_volume(event.pos[0], 'sfx')
        mouse_pos = pygame.mouse.get_pos() 
        #checking if the buttons are being hovered on or not 
        self.back_hovered = self.back_button.collidepoint(mouse_pos)
            
        self.reset_hovered = self.reset_button.collidepoint(mouse_pos)
           
    #update volume corresponding to which slider 
    def update_volume(self, x, which):
        slider = self.music_slider if which == 'music' else self.sfx_slider
        new_volume = max(0.0, min(1.0, (x - slider.x) / slider.width))
        if which == 'music':
            self.music_volume = new_volume
            self.game.audio.set_music_volume(new_volume)
        else:
            self.sfx_volume = new_volume
            self.game.audio.set_sfx_volume(new_volume)

    
        
    #draw all elements 
    def draw(self):
        #draw background of previous screen
        self.screen.blit(self.game.screen_stack[-2].background, (0, 0))

        #draw the popout rectangle 
        pygame.draw.rect(self.screen, (44, 27, 13), self.popup_rect)
        pygame.draw.rect(self.screen, (252, 163, 17), self.popup_rect, 4)

        self.screen.blit(self.settings_img, (self.popup_rect.centerx - screen_width*0.1, self.popup_rect.y - screen_height*0.05))

        # draw the sfx slider 
        pygame.draw.rect(self.screen, (200, 200, 200), self.sfx_slider)
        filled_rect = pygame.Rect(self.sfx_slider.x, self.sfx_slider.y, self.sfx_slider.width * self.sfx_volume, self.sfx_slider.height)
        pygame.draw.rect(self.screen, (252, 163, 17), filled_rect)
        self.screen.blit(self.SFX_img, (self.sfx_slider.x - screen_width*0.15, self.sfx_slider.y - screen_height*0.03))
        
        # draw the music slider 
        pygame.draw.rect(self.screen, (200, 200, 200), self.music_slider)
        filled_rect = pygame.Rect(self.music_slider.x, self.music_slider.y, self.music_slider.width * self.music_volume, self.music_slider.height)
        pygame.draw.rect(self.screen, (252, 163, 17), filled_rect)
        self.screen.blit(self.music_img, (self.music_slider.x - screen_width*0.15, self.music_slider.y - screen_height*0.015))

        # Buttons
        if(self.back_hovered):
            scaled_button = pygame.transform.smoothscale(self.back_button_img, (self.back_button.width*HOVER_SCALE, self.back_button.height*HOVER_SCALE))
            scaled_pos = self.back_button.move((-scaled_button.get_width() + self.back_button.width) // 2,(-scaled_button.get_height() + self.back_button.height) // 2  )
            self.screen.blit(scaled_button, scaled_pos)
            
        else:
            self.screen.blit(self.back_button_img, self.back_button)

        if(self.reset_hovered):
            scaled_button = pygame.transform.smoothscale(self.reset_button_img, (self.reset_button.width*HOVER_SCALE, self.reset_button.height*HOVER_SCALE))
            scaled_pos = self.reset_button.move((-scaled_button.get_width() + self.reset_button.width) // 2,(-scaled_button.get_height() + self.reset_button.height) // 2  )
            self.screen.blit(scaled_button, scaled_pos)
            
        else:       
            self.screen.blit(self.reset_button_img, self.reset_button)
        
        #to give instructions on how to quit 
        instr_text = self.font.render("Press Ctrl + W to quit game", True, (252, 163, 17))
        self.screen.blit(instr_text, (self.popup_rect.centerx - instr_text.get_width() // 2, self.popup_rect.bottom - screen_height*0.07))
