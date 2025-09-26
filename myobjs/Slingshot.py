#imports 
import pygame
from core.config import screen_height,screen_width, DARK_BROWN, g
class Slingshot:
    def __init__(self, anchor_position):
        #position of the sling shot 
        self.anchor = pygame.Vector2(anchor_position)
        #variables to check wether its launching (launching is when the rope is being streched)

        self.launching = False
        #load the image 
        self.image = pygame.image.load("images/sling.png")
        #position of the 2 points on the sling shot where the rope exist 
        self.anchor1 = pygame.Vector2(anchor_position) + pygame.Vector2((self.image.get_width()*0.15, self.image.get_height()*0.17)) #adjust according to image
        self.anchor2 = pygame.Vector2(anchor_position) + pygame.Vector2((self.image.get_width()*0.62, self.image.get_height()*0.18))#adjust according to image 
        #how much the sling is streching
        self.band_strech = 0
        #which bird im holding
        self.holding_bird = None
        #impulse = bandstrech * k 
        self.k = screen_height*0.0055
        
    def aim(self, mouse_pos):
        #function for aiming sets the bird position calculates band_strech (keeping a max limit)
        mouse_pos = pygame.Vector2(mouse_pos)
        self.launching = True
        self.band_strech = min(screen_width*0.1,self.anchor.distance_to(mouse_pos))
        if((mouse_pos - self.anchor).length()):
            self.holding_bird.position = self.band_strech*(mouse_pos - self.anchor).normalize() + self.anchor
        else:
            self.holding_bird.position = self.anchor + (self.image.get_width()*0.39, self.image.get_height()*0.17)
        
        
        
    def release(self, isP1):
        #calculates impulse and direction for impulse
        impulse = self.band_strech*self.k
        if(isP1):
            direction = self.holding_bird.position - self.anchor
        else:
            direction = self.holding_bird.position - (self.anchor + pygame.Vector2(self.image.get_width(), 0))
        
        if(direction.length()):
            direction = direction.normalize()
            self.holding_bird.apply_impulse(-impulse*direction)
        #setting parameters to define the state of the bird flying 
        self.holding_bird.launched = True
        self.launching = False
        #sling is not holding bird anymore 
        self.holding_bird = None
            
    def draw(self, screen, isP1):
        
        color_dict = {
        "red": (255, 0, 0),
        "yellow": (255, 255, 0),
        "black": (0, 0, 0),
        "blue": (173, 216, 230)  # Light blue
        }
        #drawing the sling
        screen.blit(self.image, self.anchor)
        #calculating impulse and direction 
        if(self.launching):
            impulse = self.band_strech*self.k
            if(isP1):
                direction = self.holding_bird.position - self.anchor
            else:
                direction = self.holding_bird.position - (self.anchor + pygame.Vector2(self.image.get_width(), 0))
            direction = direction.normalize()
            #no of dots and how far they are for projectile effect
            dot_count = 5
            dot_spacing = 0.8
            
            velocity = -impulse*direction
            #drawing the dots by modeling kinematics equations
            for i in range(dot_count):
                t = i * dot_spacing / 10
                x = self.holding_bird.position[0] + velocity[0] * t
                y = self.holding_bird.position[1] + velocity[1] * t + 0.5 * g * t ** 2
                #drawing according the color of the bird red bird red projectile so on
                pygame.draw.circle(screen, color_dict[self.holding_bird.type], (int(x), int(y)), 4)
            #drawing the 2 lines connecting anchor to bird
            pygame.draw.line(screen, DARK_BROWN, self.anchor1, self.holding_bird.position, 15)
            pygame.draw.line(screen, DARK_BROWN, self.anchor2, self.holding_bird.position, 15)
            
    
    def add_bird(self, bird):
        #add bird to sling 
        self.holding_bird = bird   
            