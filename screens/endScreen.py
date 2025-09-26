#imports 
import pygame
import time
from core.config import DARK_BROWN, screen_height, screen_width, HOVER_SCALE
from screens.leaderBoardScreen import LeaderboardScreen
from screens.Settings import SettingsMenu

class EndScreen:
    #initialize the class
    def __init__(self, screen, game):
        #set screen game font
        self.screen = screen
        self.game = game
        self.font = pygame.font.Font("fonts/angrybirds-regular.ttf", 100)
        
        #time for the score animation 
        self.start_time = time.time()
        self.animation_duration = 2  # 2 seconds for score animation
        
        #track of the endScreen
        self.track = "audio/MainBackground.mp3"
        
        #define text buttons 
        self.play_again_button = pygame.Rect(screen_width // 2 - screen_width * 0.15, screen_height * 0.55, screen_width * 0.3, screen_height * 0.08)
        self.exit_button = pygame.Rect(screen_width // 2 - screen_width * 0.15, screen_height * 0.65, screen_width * 0.3, screen_height * 0.08)
        self.leaderboard_button = pygame.Rect(screen_width // 2 - screen_width * 0.15, screen_height * 0.75, screen_width * 0.3, screen_height * 0.08)
        
        #set background 
        self.background = pygame.image.load("images/LoadingScreen.png").convert()
        self.background = pygame.transform.scale(self.background, (screen_width, screen_height))
        
        #popup rectangle for end
        self.popup_rect = pygame.Rect(
            screen_width * 0.1,  
            screen_height * 0.1, 
            screen_width * 0.8,  
            screen_height * 0.8  
        )
        
        #setting button 
        self.setting = pygame.image.load("images/settings.png").convert_alpha()
        self.setting = pygame.transform.smoothscale(self.setting, (screen_width*0.1, screen_width*0.1))
        self.setting_rect = pygame.Rect(screen_width*0.9, screen_height*0.05,screen_width*0.1,screen_width*0.1)
        
        #variables for the popup winner animation
        self.winner_anim_time = 0.5  
        self.winner_timer = 0.0
        self.winner_scale = 0  
        self.winner_pos = (screen_width // 2, screen_height *0.2) 
        
        #red and black bird 
        self.bottom_left_icon = pygame.image.load("images/Redshowdown.png").convert_alpha()
        self.bottom_right_icon = pygame.image.load("images/Black.png").convert_alpha()

        # Scale them to fit the corners
        self.bottom_left_icon = pygame.transform.smoothscale(self.bottom_left_icon, (screen_width * 0.23, (screen_width * self.bottom_left_icon.get_height() * 0.23)/self.bottom_left_icon.get_width()))
        self.bottom_right_icon = pygame.transform.smoothscale(self.bottom_right_icon, (screen_width * 0.23, (screen_width * self.bottom_right_icon.get_height() * 0.23)/self.bottom_right_icon.get_width()))
        
        #The winner according to the score of the players 
        self.winner = self.game.player1.name if self.game.player1.score > self.game.player2.score else \
                        self.game.player2.name if self.game.player1.score < self.game.player2.score else\
                        "NoOne"
                        
        #text for winner, play again, exit, leaderboard
        self.winner_text = self.render_text_with_outline(f"{self.winner} Wins!", (255,245,194), (0,0,0), 6)
        self.play_again_text = self.render_text_with_outline("Play Again",(255,245,194), (0,0,0), 4)
        self.exit_text = self.render_text_with_outline("Exit", (255,245,194), (0,0,0), 4)
        self.leaderboard_text = self.render_text_with_outline("Leaderboard", (255,245,194), (0,0,0), 4)
        #variable for waiting to show winner 
        self.showWinner = False
        
        #text with bigger font for when hovered on (for buttons)
        hover_font = pygame.font.Font("fonts/angrybirds-regular.ttf", int(self.font.get_height() * HOVER_SCALE))
        self.play_again_hover_text = self.render_text_with_outline("Play Again", (255,245,194), (0,0,0), 4, font=hover_font)
        self.exit_hover_text = self.render_text_with_outline("Exit", (255,245,194), (0,0,0), 4, font=hover_font)
        self.leaderboard_hover_text = self.render_text_with_outline("Leaderboard", (255,245,194), (0,0,0), 4, font=hover_font)
        
        #label above the score 
        self.player1_label_text = self.render_text_with_outline(self.game.player1.name, (255,245,194), (0,0,0), 4)
        self.player2_label_text = self.render_text_with_outline(self.game.player2.name, (255,245,194), (0,0,0), 4)
    
    #function for loading text with and outline    
    def render_text_with_outline(self, text, text_color, outline_color, outline_width,font = None):
            if(font == None):
                font = self.font
            base = font.render(text, True, text_color)
            outline = pygame.Surface((base.get_width() + 2 * outline_width,base.get_height() + 2 * outline_width),pygame.SRCALPHA)

            # Draw outline by rendering the text multiple times around the center
            for dx in range(-outline_width, outline_width + 1):
                for dy in range(-outline_width, outline_width + 1):
                    if dx != 0 or dy != 0:
                        pos = (dx + outline_width, dy + outline_width)
                        outline.blit(font.render(text, True, outline_color), pos)

            # Draw the main text in the center
            outline.blit(base, (outline_width, outline_width))
            return outline
        
    #animation for score building up 
    def animate_score(self, score, x, y):
        elapsed_time = time.time() - self.start_time
        max_score = score
        if elapsed_time < self.animation_duration:
            # Calculate the animated score (linearly varying from 0 to score)
            current_score = int(max_score * (elapsed_time / self.animation_duration))
        else:
            current_score = max_score
            #start animation to show winner 
            self.showWinner = True

        score_text = self.font.render(str(current_score), True, (255, 255, 255))
        self.screen.blit(score_text, (x, y))

    
    # draw all the buttons in this class
    def draw_buttons(self):
        mouse_pos = pygame.mouse.get_pos()

        buttons = [
            (self.play_again_text, self.play_again_hover_text, self.play_again_button),
            (self.exit_text, self.exit_hover_text, self.exit_button),
            (self.leaderboard_text, self.leaderboard_hover_text, self.leaderboard_button)
        ]
        #check for hovering and draw
        for normal_text, hover_text, rect in buttons:
            if rect.collidepoint(mouse_pos):
                text_surface = hover_text
            else:
                text_surface = normal_text
    

            text_rect = text_surface.get_rect(center=rect.center)
            self.screen.blit(text_surface, text_rect)
            
        #draw setting button 
        if self.setting_rect.collidepoint(mouse_pos):
            self.draw_hovered_setting()
        else:
            self.screen.blit(self.setting, self.setting_rect)

    #draw hovered setting
    def draw_hovered_setting(self):
        scaled_setting = pygame.transform.smoothscale(self.setting,( int(self.setting_rect.width*HOVER_SCALE), int(self.setting_rect.height*HOVER_SCALE)))
        scaled_pos = self.setting_rect.move((-scaled_setting.get_width() + self.setting_rect.width) // 2,(-scaled_setting.get_height() + self.setting_rect.height) // 2  )
        
        self.screen.blit(scaled_setting, scaled_pos)
        
    #animation for drawing winner
    def animate_winner_text(self):
        #only animate if self.showWinner is true
        if self.showWinner:
            self.winner_timer += 1/60
            progress = min(self.winner_timer / self.winner_anim_time, 1)
            self.winner_scale = progress

            if progress >= 1:
                self.showWinner = False
                self.winner_scale = 1

        # Drawing winner text (scaling effect)
        scaled_font_size = int(screen_height * 0.08 * self.winner_scale)
        if scaled_font_size > 0:
            winner_font = pygame.font.Font("fonts/angrybirds-regular.ttf", scaled_font_size)
            self.winner_text = self.render_text_with_outline(f"{self.winner} Wins!", (255,245,194), (0,0,0), 6, winner_font)
            winner_rect = self.winner_text.get_rect(center=self.winner_pos)
            self.screen.blit(self.winner_text, winner_rect)
              
    #draw all elements
    def draw(self):
        
        self.screen.fill((0, 0, 0))
        self.screen.blit(self.background, (0, 0))

        #draw the endscreen popup
        pygame.draw.rect(self.screen, (44, 27, 13), self.popup_rect)
        pygame.draw.rect(self.screen, (252, 163, 17), self.popup_rect, 4)
        
        #call animate winner 
        self.animate_winner_text()

        # Animate scores
        self.screen.blit(self.player1_label_text, (screen_width*0.2, screen_height*0.3))
        self.screen.blit(self.player2_label_text, (screen_width*0.7, screen_height*0.3))
        self.animate_score(self.game.player1.score, screen_width*0.23, screen_height*0.4)
        self.animate_score(self.game.player2.score, screen_width*0.73, screen_height*0.4)    

        # Draw buttons
        self.draw_buttons()
        
        #draw 2 bird on endScreens
        self.screen.blit(self.bottom_left_icon, (screen_width*0.1, screen_height*0.9 - self.bottom_left_icon.get_height()))
        self.screen.blit(self.bottom_right_icon, (screen_width*0.9 - self.bottom_right_icon.get_width(), screen_height*0.9 - self.bottom_right_icon.get_height()))

    def handle_events(self):
        for event in pygame.event.get():
            #handle the quiting event
            if event.type == pygame.QUIT:
                    self.game.quit()
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LCTRL] and keys[pygame.K_w]:
                self.game.quit()    
            
            #handle the clicking of buttons and do event accorddingly 
            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.play_again_button.collidepoint(event.pos):
                    self.game.restart()
                    self.game.audio.play_sfx()
                if self.exit_button.collidepoint(event.pos):
                    self.game.audio.play_sfx()
                    self.game.quit()
                if self.leaderboard_button.collidepoint(event.pos):
                    self.game.audio.play_sfx()
                    self.game.push_Screen(LeaderboardScreen(self.game, self.screen))
                elif self.setting_rect.collidepoint(pygame.mouse.get_pos()):
                    self.game.audio.play_sfx()
                    self.game.push_Screen(SettingsMenu( self.game, self.screen))
                pass
            
    

