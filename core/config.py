import pygame
#some colors
DARK_BROWN = (44, 27, 13)
SUNSET_ORANGE = (252, 163, 17)

INLINE_COLOR = (255, 255,255)
OUTLINE_COLOR = DARK_BROWN
#pygame info for screen_width and screen_height
pygame.init()
INFO = pygame.display.Info()
screen_width = INFO.current_w
screen_height = INFO.current_h
CLOCK = pygame.time.Clock()
#setting gravity and dt one frame of time 
g = screen_height
t = 1/60

#setting the scale for enlargment when hovering ove a button 
HOVER_SCALE = 1.2