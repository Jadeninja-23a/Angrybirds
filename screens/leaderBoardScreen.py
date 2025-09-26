#imports 
import pygame
import sys
from core.config import screen_height, screen_width, HOVER_SCALE

class LeaderboardScreen:
    #initialize class
    def __init__(self, game, screen):
        #game,screen,leaderboard, fonts
        self.game = game
        self.screen = screen
        self.leaderboard = self.game.leaderBoard
        self.font = pygame.font.Font("fonts/angrybirds-regular.ttf", int(screen_height * 0.05))
        self.small_font = pygame.font.Font("fonts/angrybirds-regular.ttf", int(screen_height * 0.035))
        #audio track is same as previous one 
        self.track = self.game.screen_stack[-1].track

        #popup for screen
        self.popup_rect = pygame.Rect(
            screen_width * 0.05,
            screen_height * 0.05,
            screen_width * 0.9,
            screen_height * 0.9
        )

        #exit button and text
        self.exit_text = self.render_text_with_outline("Back", (255, 245, 194), (0, 0, 0), 4)
        self.exit_button = self.exit_text.get_rect()
        self.exit_button.topright = (self.popup_rect.right - screen_width * 0.02, self.popup_rect.top + screen_height * 0.02)
        self.exit_hovered = False

    
    #a function that renders text with outline 
    def render_text_with_outline(self, text, color, outline_color, outline_width):
        base = self.font.render(text, True, color)
        outline = self.font.render(text, True, outline_color)
        image = pygame.Surface((base.get_width() + outline_width * 2, base.get_height() + outline_width * 2), pygame.SRCALPHA)
        #shifts text left and right and up and down by the outline width and draws the text
        for dx in range(-outline_width, outline_width + 1):
            for dy in range(-outline_width, outline_width + 1):
                if dx != 0 or dy != 0:
                    image.blit(outline, (dx + outline_width, dy + outline_width))
        #keeps the original text with inline color over the shifted text left and right gives an illusion of outline 
        image.blit(base, (outline_width, outline_width))
        return image

    #handle events
    def handle_events(self):
        
        for event in pygame.event.get():
            #quit game 
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LCTRL] and keys[pygame.K_w]:
                pygame.quit()
                sys.exit()
            
            #check if exit button is clicked and exit 
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if self.exit_button.collidepoint(event.pos):
                        self.game.audio.play_sfx()
                        self.game.pop_Screen()

        #check for hovering 
        mouse_pos = pygame.mouse.get_pos()
        self.exit_hovered = self.exit_button.collidepoint(mouse_pos)

    #draw all the elements
    def draw(self):
        #keep the previous screens background 
        self.screen.blit(self.game.screen_stack[-2].background, (0, 0))

        #draw the popup rectangle 
        pygame.draw.rect(self.screen, (44, 27, 13, 180), self.popup_rect)
        pygame.draw.rect(self.screen, (252, 163, 17), self.popup_rect, 4)

        #draw the leaderboard text 
        title_text = self.font.render("Leaderboard", True, (255, 245, 194))
        title_rect = title_text.get_rect(center=(self.popup_rect.centerx, self.popup_rect.top + screen_height * 0.08))
        self.screen.blit(title_text, title_rect)
        
        #get the leaderboard scores
        scores = self.leaderboard.get_scores()

        #iterate through scores and output each and every one of them 
        start_y = title_rect.bottom + screen_height * 0.05
        spacing = screen_height * 0.07

        for idx, entry in enumerate(scores):
            name_text = self.small_font.render(f"{idx+1}. {entry['name']}", True, (255, 245, 194))
            score_text = self.small_font.render(str(entry['score']), True, (255, 245, 194))

            name_pos = (self.popup_rect.left + screen_width * 0.1, start_y + idx * spacing)
            score_pos = (self.popup_rect.right - screen_width * 0.2, start_y + idx * spacing)

            self.screen.blit(name_text, name_pos)
            self.screen.blit(score_text, score_pos)

        # Draw exit button
        if self.exit_hovered:
            scaled_button = pygame.transform.smoothscale(self.exit_text, (int(self.exit_button.width * HOVER_SCALE), int(self.exit_button.height * HOVER_SCALE)))
            scaled_pos = self.exit_button.move((-scaled_button.get_width() + self.exit_button.width) // 2, (-scaled_button.get_height() + self.exit_button.height) // 2)
            self.screen.blit(scaled_button, scaled_pos)
        else:
            self.screen.blit(self.exit_text, self.exit_button)
