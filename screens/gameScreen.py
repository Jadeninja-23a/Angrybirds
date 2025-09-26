#imports
import pygame, sys
from core.config import screen_height, screen_width, HOVER_SCALE, OUTLINE_COLOR, INLINE_COLOR, INLINE_COLOR, OUTLINE_COLOR
from screens.Settings import SettingsMenu
from myobjs.Slingshot import Slingshot
from myobjs.Block import Block
from myobjs.birds import bird
from myobjs.bullet import Bullet
import math
import random 
from myobjs.Players import Player
from screens.endScreen import EndScreen
class gameScreen:
    def __init__(self, screen, game):
        #set screen, game and track
        self.screen = screen
        self.game = game
        self.track = "audio/game.mp3"
        #setting image and button
        self.setting = pygame.image.load("images/settings.png").convert_alpha()
        self.setting = pygame.transform.smoothscale(self.setting, (screen_width*0.05, screen_width*0.05))
        self.setting_rect = pygame.Rect(screen_width*0.95, screen_height*0.02,screen_width*0.05,screen_width*0.05)
        self.setting_hovered = False
        #Revovler abiltiy button and image 
        self.revolverAbilityp1 = pygame.image.load("images/revolverLeft.png").convert_alpha()
        self.revolverAbilityp1Rect = pygame.Rect(screen_width*0.1, screen_height*0.1,screen_width*0.1,screen_height*0.25)
        
        #Different bird image when ability is activated 
        self.revolverRedBird = pygame.image.load("images/Redshowdown.png").convert_alpha()
        self.revolverRedBird = pygame.transform.smoothscale(self.revolverRedBird,(screen_width*0.04, (self.revolverRedBird.get_height()* screen_width*0.04)/ self.revolverRedBird.get_width()))
        
        #can I activate my ability now 
        self.revolver1_active = False
        #Is the ability activated or not 
        self.revolver1_ability_active = False
        #bullet to shoot from the gun
        self.bullet = None
                    
        #Background
        self.background = pygame.image.load("images/GameBackground.png").convert()
        self.background = pygame.transform.scale(self.background, (screen_width, screen_height*0.95))
        
        #ground
        self.ground = pygame.Rect(0, screen_height*0.91, screen_width, screen_height* 0.05)
        
        #Fight image
        self.fight = pygame.image.load("images/Fight.png").convert_alpha()
        self.fight = pygame.transform.smoothscale(self.fight, (self.fight.get_width(), self.fight.get_height()))
        
        #Choose your bird image 
        self.choose_bird = pygame.image.load("images/ChooseYourBird.png").convert_alpha()
        self.choose_bird =  pygame.transform.smoothscale(self.choose_bird, (self.choose_bird.get_width(), self.choose_bird.get_height()))
        
        #set font 
        self.font = pygame.font.Font("fonts/angrybirds-regular.ttf", 150)
        
        #set starting time for fight animatiion
        self.fight_anim_start = pygame.time.get_ticks()
        
        #animation duration
        self.anim_duration = 1000
        
        #flags for choose your bird animation 
        self.choose_bird_anim = False
        self.choose_bird_anim_just_start = False
        self.choose_bird_anim_start = 0
        
        #game just started
        self.starting = True
        
        #flags for deciding which stage of the game is it 
        self.choose_bird_stage = False
        self.launch_bird_stage = False
        self.launching_bird_stage = False
        self.flying_bird_stage = False
        #launch is before touching the bird launching is while dragging the bird and flying is after bird is launched 
        
        
        #Right and Left wall
        self.rightwall = pygame.Rect(screen_width, 0, screen_width*0.1, screen_height)
        self.leftwall = pygame.Rect(-screen_width*0.1, 0, screen_width*0.1, screen_height)
        
        
        
        
        #flag for knowing when to endgame 
        self.finishGame = False
        
        
        #flags for endgame animation
        self.endGame = False
        self.endGamejustStart = False
        self.endGameStart = 0
        
        #flag for actually going for to endscreen
        self.endGameforReal = False
        
        #flags for player name animation
        self.player_anim = False
        self.player_anim_just_start = False
        self.player_anim_start = 0
        
        #flag for showing last round
        self.last_round = False
        
        #flags for showing last round animation
        self.last_round_just_start = False
        self.last_round_start = 0
        self.currentplayer = self.game.player2
        
        #bird in action
        self.bird_in_action = None
        
        #timer for starting the next turn after turn over
        self.turnOverTimer = 0
        
        #state for checking if a collision with a block occured(to prevent infinite collsion)
        self.collided_block = False 
        self.just_collided = False
        
        #text for player name, last round, end game animation
        self.player1text = self.render_text_with_outline(self.game.player1.name + "'s Turn", (255, 245, 194), OUTLINE_COLOR, 6)
        self.player2text = self.render_text_with_outline(self.game.player2.name + "'s Turn", (255, 245, 194), OUTLINE_COLOR, 6)
        self.last_round_text = self.render_text_with_outline("Last Round", (255, 245, 194), OUTLINE_COLOR, 6)
        
        self.end_game_text = self.render_text_with_outline("Game Over", (255, 245, 194), OUTLINE_COLOR, 6)
        
        #text for round number 
        self.round_text = self.render_text_with_outline(f"Round \n     {min(self.game.player2.turnsPlayed + 1, 10)}", INLINE_COLOR, OUTLINE_COLOR, 6)
        self.round_text = pygame.transform.smoothscale(self.round_text, (self.round_text.get_width()*1.5,self.round_text.get_height()*1.5) )
    
    #draw all the elments
    def draw(self):
        
        self.screen.fill((0,0,0))
        self.screen.blit(self.background, (0,0))
        #draw both the structures and also constantly update their targetYs(for falling down)
        for i in range(0,len(self.game.player1.structure)):
            for j in range(0,len(self.game.player1.structure[i])):
                if self.game.player1.structure[i][j]:
                    self.game.player1.structure[i][j].draw(self.screen) 
                    self.game.player1.structure[i][j].targetY = screen_height*0.91 - (j+1/2)*screen_width*0.045      
                    if(self.game.player1.structure[i][j]. updatePosition(self.game)):
                        self.game.player2.blocksDestroyed += 1
                        self.game.player1.structure[i][j] = None
                               
        for i in range(0,len(self.game.player2.structure)):
            for j in range(0,len(self.game.player2.structure[i])):
                if self.game.player2.structure[i][j]:
                    self.game.player2.structure[i][j].draw(self.screen)
                    self.game.player2.structure[i][j].targetY = screen_height*0.91 - (j+1/2)*screen_width*0.045
                    if(self.game.player2.structure[i][j]. updatePosition(self.game)):
                        self.game.player1.blocksDestroyed += 1
                        self.game.player2.structure[i][j] = None
        
        #call draw ability and use ability
        self.drawAbility()
        
        #setting
        if(self.setting_hovered):
            scaled_setting = pygame.transform.smoothscale(self.setting,( int(self.setting_rect.width*HOVER_SCALE), int(self.setting_rect.height*HOVER_SCALE)))
            scaled_pos = self.setting_rect.move((-scaled_setting.get_width() + self.setting_rect.width) // 2,(-scaled_setting.get_height() + self.setting_rect.height) // 2  )
        
            self.screen.blit(scaled_setting, scaled_pos)
        else:
            self.screen.blit(self.setting, self.setting_rect)
            
        #draw both the slingshots
        self.game.player1.sling.draw(self.screen,self.currentplayer.isP1)
        self.game.player2.sling.draw(self.screen,self.currentplayer.isP1)
        
        #depending on state calling functions to draw animations some of the other flags are managed internally in the function
        
        #drawing fight if game just started
        if(self.starting):
            self.draw_fight()

        if(not self.endGame):
            self.draw_chooseYourBird()
            self.draw_name()
        else:
            self.end_game()
            
        if(self.last_round):
            self.lastround()
        if(self.choose_bird_stage):
            self.showBirds(self.currentplayer)
        if(self.flying_bird_stage):
            #updating bird position velocity
            self.bird_in_action.update(1/60)
        if(self.bird_in_action):
            self.draw_game_info()
            self.bird_in_action.draw(self.screen)
            
        #drawing both the birds next to the slingshot     
        if(len(self.game.player1.birds) == 2):
            for i in range(0,2):
                img = self.game.player1.birds[i].image
                self.screen.blit(img, (self.game.player1.sling.anchor[0] - img.get_width()*1.5*(i+1), screen_height*0.91 - img.get_height()))
        
        if(len(self.game.player2.birds) == 2):
            for i in range(0,2):
                img = self.game.player2.birds[i].image
                self.screen.blit(img, (self.game.player2.sling.anchor[0] + self.game.player2.sling.image.get_width() + img.get_width()*(0.5 + 1.5*i), screen_height*0.91 - img.get_height()))
        
            
    #function for checking wether block and bird are compatible and returns the damage factor constant accordingly
    def check_compatibility(self, bird, block, k1, k2, k3):
    # First, special case for red bird
        if bird.type == "red":
            return k2
    # Mapping bird types to block types
        compatibility = {
            "yellow": "wood",
            "black": "stone",
            "blue": "ice"
        }
    # Check compatibility
        expected_block_type = compatibility.get(bird.type)
        if expected_block_type == block.type:
            return k1
        else:
            return k3
 
            
    #function to render text with outline
    def render_text_with_outline(self, text, text_color, outline_color, outline_width):
            base = self.font.render(text, True, text_color)
            outline = pygame.Surface((base.get_width() + 2 * outline_width,base.get_height() + 2 * outline_width),pygame.SRCALPHA)

            # Draw outline by rendering the text multiple times around the center
            for dx in range(-outline_width, outline_width + 1):
                for dy in range(-outline_width, outline_width + 1):
                    if dx != 0 or dy != 0:
                        pos = (dx + outline_width, dy + outline_width)
                        outline.blit(self.font.render(text, True, outline_color), pos)

            # Draw the main text in the center
            outline.blit(base, (outline_width, outline_width))
            return outline

    #function for handling events
    def handle_events(self):
        
        #calling use Ability function
        self.useAbility(self.screen)
        
        #updating both the structures if any of the blocks got destroyed
        for i in range(0,len(self.game.player1.structure)):
            for j in range(1,len(self.game.player1.structure[i])):
                if self.game.player1.structure[i][j] is not None and self.game.player1.structure[i][j-1] is None:
                    self.game.player1.structure[i][j-1] = self.game.player1.structure[i][j]
                    self.game.player1.structure[i][j] = None                    
                    
        for i in range(0,len(self.game.player2.structure)):
            for j in range(1,len(self.game.player2.structure[i])):
                if self.game.player2.structure[i][j] is not None and self.game.player2.structure[i][j-1] is None:
                    self.game.player2.structure[i][j-1] = self.game.player2.structure[i][j]
                    self.game.player2.structure[i][j] = None 
        
        #if there is a bird in action calculate the magnitude of its velocity
        if(self.bird_in_action):
            vmag = math.sqrt(self.bird_in_action.velocity[0]**2 + self.bird_in_action.velocity[1]**2)
            #if the bird in action is red show the ability button 
            if(self.bird_in_action.type == "red" and self.launch_bird_stage and self.currentplayer.ability):
                self.revolver1_active = True
            else:
                self.revolver1_active = False
        else:
            vmag = 0    
            self.revolver1_active = False
            

        mouse_pos = pygame.mouse.get_pos()
        
        #If the game actually ended (including animation of endgame) calculate the score of the players add it to the leaderboard and push the leaderboard screen class
        if self.endGameforReal:
                self.game.player1.score = self.game.player1.blocksDestroyed * 100 + int(self.game.player1.damageDone)   + (1000 if self.game.player1.blocksDestroyed >= 8 else 0)
                self.game.player1.score = int(self.game.player1.score/(math.sqrt(self.game.player1.turnsPlayed)*0.5) )
                self.game.player2.score = self.game.player2.blocksDestroyed * 100 + int(self.game.player2.damageDone)  + (1000 if self.game.player2.blocksDestroyed >= 8 else 0)
                self.game.player2.score = int(self.game.player2.score/(math.sqrt(self.game.player2.turnsPlayed)*0.5) )
                self.game.leaderBoard.add_score(self.game.player1.name, self.game.player1.score)
                self.game.leaderBoard.add_score(self.game.player2.name, self.game.player2.score)
                self.game.push_Screen(EndScreen(self.screen, self.game))
                
                
        for event in pygame.event.get():
            #quit game event
            if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            
            keys = pygame.key.get_pressed()
            if keys[pygame.K_LCTRL] and keys[pygame.K_w]:
                pygame.quit()
                sys.exit()
              
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    #check for setting button
                    if self.setting_rect.collidepoint(event.pos):
                        self.game.audio.play_sfx()
                        self.game.push_Screen(SettingsMenu(self.game, self.screen))
                    #check wether ability is being used or not this turn and set flags to mark that and change image and play a cool sfx
                    if self.revolver1_active:
                        if self.revolverAbilityp1Rect.collidepoint(event.pos):
                            self.revolver1_ability_active = True
                            self.game.audio.play_sfx("audio/RevolverLoad.mp3")
                            self.currentplayer.ability = False
                            self.bird_in_action.image = self.revolverRedBird
                            if(not self.currentplayer.isP1):
                                #flip the bird if its player 2
                                self.bird_in_action.image = pygame.transform.flip(self.bird_in_action.image, True, False)
                                
                    #if its the choose bird stage check for which bird is being chosen and add them to the slingshot and change flags to indicate which state the game is in
                    if self.choose_bird_stage:
                        for i in range(0,3):
                            if(self.currentplayer.bird_choices_rect[i].collidepoint(mouse_pos)):
                                self.currentplayer.sling.add_bird(bird(self.currentplayer.birds[i].type, self.currentplayer.sling.anchor, self.currentplayer.isP1))
                                self.bird_in_action = self.currentplayer.sling.holding_bird
                                self.bird_in_action.position = (self.currentplayer.sling.anchor + pygame.Vector2(self.currentplayer.sling.image.get_width()*0.39, self.currentplayer.sling.image.get_height()*0.17))
                                if (not self.currentplayer.isP1):
                                    self.bird_in_action.position = (self.currentplayer.sling.anchor + pygame.Vector2(self.currentplayer.sling.image.get_width()*0.61, self.currentplayer.sling.image.get_height()*0.17))
                                self.currentplayer.birds.pop(i)
                                self.choose_bird_stage = False
                                self.launch_bird_stage = True      
                    #check wether birds been clicked on for dragging and shooting (changing states)
                    if self.launch_bird_stage and self.currentplayer.sling.holding_bird.Rect.collidepoint(mouse_pos):
                        self.launch_bird_stage = False
                        self.launching_bird_stage = True   
                        
            #if the bird is being aimed check for wether its been released
            if self.launching_bird_stage:
                self.currentplayer.sling.aim(mouse_pos)
                if event.type == pygame.MOUSEBUTTONUP:
                    #release the bird, let it fly, play a random launching audio and change flags 
                    self.currentplayer.sling.release(self.currentplayer.isP1)
                    self.game.audio.play_sfx(random.choice(["audio/heeyahCowboy.mp3" , "audio/yeehawcowboyYell.mp3"]))
                    self.launching_bird_stage = False
                    self.flying_bird_stage = True
                    
        #checkin weither bird collided with the ground
        if self.bird_in_action and self.ground.colliderect(self.bird_in_action.Rect) and (self.bird_in_action.velocity[1] > 0):
            #cannot use ability after collision
            self.revolver1_ability_active = False
            #bird not rolling
            if(not self.bird_in_action.rolling):
                #if bird did not collide with block till now play collision audio
                if(not self.collided_block):
                    self.game.audio.play_sfx("audio/oofCollision.mp3")
                #change x direction velocity (friction )
                self.bird_in_action.velocity[0] = 0.3*self.bird_in_action.velocity[0]
                self.bird_in_action.angularVelocity += (0.7 * self.bird_in_action.velocity[0])/(self.bird_in_action.Rect.y - self.bird_in_action.position[1])
                #change y direction velocity (coefficient of restitution)
                self.bird_in_action.velocity[1] = -0.35*self.bird_in_action.velocity[1]
            else:
                #if rolling then make it roll slower
                self.bird_in_action.velocity[0] = 0.99 * self.bird_in_action.velocity[0]
            
            #if bird is on the ground with negligible y velocity make it roll 
            if(abs(self.bird_in_action.velocity[1])<screen_height*0.1):
                self.bird_in_action.velocity[1] = 0.01
                self.bird_in_action.rolling = True
        
        #if the bird is rolling and became very slow start the countdown for turn over
        if(self.bird_in_action and self.bird_in_action.rolling):
            if(abs(self.bird_in_action.velocity[0]) < screen_width* 0.015):
                self.bird_in_action.velocity[0] = 0
                self.turnOverTimer += 1/60
        
        #check collision with right wall and left wall and do events accordingly (friction sfx etc)
        if self.bird_in_action and self.rightwall.colliderect(self.bird_in_action.Rect) and self.bird_in_action.velocity[0] > 0:
            self.revolver1_ability_active = False
            self.game.audio.play_sfx("audio/oofCollision.mp3")
            self.bird_in_action.velocity[0] = -0.3 * self.bird_in_action.velocity[0]
            if(not self.bird_in_action.rolling):
                self.bird_in_action.velocity[1] = 0.7 * self.bird_in_action.velocity[1]
                self.bird_in_action.angularVelocity += (-0.3* self.bird_in_action.velocity[1])/(self.bird_in_action.Rect.y - self.bird_in_action.position[1])

        if self.bird_in_action and self.leftwall.colliderect(self.bird_in_action.Rect) and self.bird_in_action.velocity[0] < 0:
            self.revolver1_ability_active = False
            self.game.audio.play_sfx("audio/oofCollision.mp3")
     
            self.bird_in_action.velocity[0] = -0.3 * self.bird_in_action.velocity[0]
            if(not self.bird_in_action.rolling):
                self.bird_in_action.velocity[1] = 0.7 * self.bird_in_action.velocity[1]
                self.bird_in_action.angularVelocity += (-0.3* self.bird_in_action.velocity[1])/(self.bird_in_action.Rect.y - self.bird_in_action.position[1])
                
        #finish and change turn by setting certain flags and parameters and reseting some stuff
        if(self.turnOverTimer >= 0.5):
            self.flying_bird_stage = False
            self.turnOverTimer = 0
            self.currentplayer.turnsPlayed += 1
            self.update_game_info()
            self.bird_in_action = None
            self.collided_block = False
            self.just_collided = False
            self.bullet = None
            #call and start endgame animation if game finished
            if(self.finishGame and not self.currentplayer.isP1):
                self.endGame = True
                self.endGamejustStart = True
            elif(self.game.player2.blocksDestroyed >= 8 or self.game.player2.turnsPlayed >= 10):
                self.endGame = True
                self.endGamejustStart = True
            #show last round if its last round otherwise just call change turn
            elif((self.game.player2.turnsPlayed == 9 and not self.currentplayer.isP1) or (self.game.player1.blocksDestroyed == 8 and self.currentplayer.isP1)):
                self.last_round = True
                self.last_round_just_start = True
                #(call change turn at ending of last round animation)
            else:   
                self.changeTurn()
                
            
            
        
        if self.just_collided:
            self.collided_block = True
        
        #if Its second players chance 
        if(not self.currentplayer.isP1): 
            #loop through every block in player 1's structure and check if block took damage etc   
            for i in range(0,len(self.game.player1.structure)):
                for j in range(0,len(self.game.player1.structure[i])):
                    
                    #check for damage by bullet 
                    if(self.bullet and self.game.player1.structure[i][j] and self.bullet.rect.colliderect(self.game.player1.structure[i][j]) and not self.game.player1.structure[i][j].hitbybullet):
                        blockDestroyed = self.game.player1.structure[i][j].take_damage(60, self.game)
                        self.game.player1.structure[i][j].hitbybullet = True
                        #so doesnt take multiple ticks of damage by mistake 
                        self.game.player1.structure[i][j].update()
                        self.currentplayer.damageDone += 60
                        if(blockDestroyed):
                            #update structure if block got destroyed 
                            self.currentplayer.blocksDestroyed += 1
                            self.game.player1.structure[i][j] = None
                        
                        
                    #check for damage by bird   
                    if self.bird_in_action and self.game.player1.structure[i][j] and self.game.player1.structure[i][j].rect.colliderect(self.bird_in_action.Rect) and not self.collided_block and not self.endGame:
                        #get damage factor 
                        k = self.check_compatibility(self.bird_in_action, self.game.player1.structure[i][j],4.0,2.4,1)
                        #do damage and collided 
                        blockDestroyed = self.game.player1.structure[i][j].take_damage(abs(vmag * k *0.01), self.game)
                        self.game.player1.structure[i][j].update()
                        self.game.audio.play_sfx("audio/oofCollision.mp3")
                        self.currentplayer.damageDone += abs(vmag*k*0.01)
                        #cant use ability after hitting block
                        self.revolver1_ability_active = False

                        #just collided such that doesnt get called infinitely and get stuck on the block 
                        # want to check all other blocks in that frame for damage otherwise damages the first block and none of the others 
                        #thats why self.collided gets updated by just collided after one full loop
                        if not self.just_collided:
                            #update physics coeffitient of restitution, friction , rolling
                            if(self.bird_in_action.position[1] > self.game.player1.structure[i][j].position[1] - (self.game.player1.structure[i][j].rect.height)/2 or j<len(self.game.player1.structure[i]) -1):
                                self.bird_in_action.velocity[0] = -0.3 * self.bird_in_action.velocity[0]
                            else:
                                self.bird_in_action.velocity[0] = 0.8*self.bird_in_action.velocity[0]
                                self.bird_in_action.angularVelocity += (0.2 * self.bird_in_action.velocity[0])/(self.bird_in_action.Rect.y - self.bird_in_action.position[1])
                                self.bird_in_action.velocity[1] = -0.5*self.bird_in_action.velocity[1]
                        
                            if(not self.bird_in_action.rolling):
                                self.bird_in_action.velocity[1] = 0.7 * self.bird_in_action.velocity[1]
                                self.bird_in_action.angularVelocity += (-0.3* self.bird_in_action.velocity[1])/(self.bird_in_action.Rect.y - self.bird_in_action.position[1])
                        
                        if(blockDestroyed):
                            self.currentplayer.blocksDestroyed += 1
                            self.game.player1.structure[i][j] = None
                        
                        self.just_collided = True
                        
                    
        #check same thing with but player 2 structures when player 1 is playing                
        else:
            for i in range(0,len(self.game.player2.structure)):
                for j in range(0,len(self.game.player2.structure[i])):
                    
                    if(self.bullet and self.game.player2.structure[i][j] and self.bullet.rect.colliderect(self.game.player2.structure[i][j]) and not self.game.player2.structure[i][j].hitbybullet):
                        blockDestroyed = self.game.player2.structure[i][j].take_damage(60,self.game) 
                        self.game.audio.play_sfx("audio/oofCollision.mp3")
                        self.game.player2.structure[i][j].hitbybullet = True
                        self.game.player2.structure[i][j].update()
                        self.currentplayer.damageDone += 60
                        if(blockDestroyed):
                            self.currentplayer.blocksDestroyed += 1
                            self.game.player2.structure[i][j] = None
                    
                    if self.bird_in_action and self.game.player2.structure[i][j] and self.game.player2.structure[i][j].rect.colliderect(self.bird_in_action.Rect) and not self.collided_block: 
                        k = self.check_compatibility(self.bird_in_action, self.game.player2.structure[i][j],4.0,2.4,1)
                        
                        blockDestroyed = self.game.player2.structure[i][j].take_damage(abs(vmag * k *0.01), self.game)
                        self.game.player2.structure[i][j].update()
                        
                        self.revolver1_ability_active = False
                        
                        self.currentplayer.damageDone += abs(vmag*k*0.01)
                        
                        if not self.just_collided:
                            if(self.bird_in_action.position[1] > self.game.player2.structure[i][j].position[1] - (self.game.player2.structure[i][j].rect.height)/2 or j<3):
                                self.bird_in_action.velocity[0] = -0.3 * self.bird_in_action.velocity[0]
                            else:
                                self.bird_in_action.velocity[0] = 0.8*self.bird_in_action.velocity[0]
                                self.bird_in_action.angularVelocity += (0.2 * self.bird_in_action.velocity[0])/(self.bird_in_action.Rect.y - self.bird_in_action.position[1])
                                self.bird_in_action.velocity[1] = -0.5*self.bird_in_action.velocity[1]
                            if(not self.bird_in_action.rolling):
                                self.bird_in_action.velocity[1] = 0.7 * self.bird_in_action.velocity[1]
                                self.bird_in_action.angularVelocity += (-0.3* self.bird_in_action.velocity[1])/(self.bird_in_action.Rect.y - self.bird_in_action.position[1])
                        self.just_collided = True 
                        if(blockDestroyed):
                                self.currentplayer.blocksDestroyed += 1
                                self.game.player2.structure[i][j] = None
        
        #setting flag if setting button is hovered
        self.setting_hovered = self.setting_rect.collidepoint(mouse_pos)
        
    #draw fight animation 
    def draw_fight(self):
        if(pygame.time.get_ticks() < self.anim_duration + self.fight_anim_start):
            t= (pygame.time.get_ticks() - self.fight_anim_start)/self.anim_duration
            start_scale = 8.0 
            end_scale = 2.0
            ease = 1 - math.exp(-17*t)
            scale = start_scale + (end_scale - start_scale)*ease
            #set the scale according to exponential scaling function
            
        elif(pygame.time.get_ticks() < self.fight_anim_start + self.anim_duration + 300):
            scale = 2.0
            #let scale be constant for a while
        else: 
            scale = 0
            self.starting = False
            self.changeTurn()
        #show the image
        scaled_fight = pygame.transform.smoothscale(self.fight, (self.fight.get_width()*scale, self.fight.get_height()*scale))
        rect = scaled_fight.get_rect(center = self.screen.get_rect().center)
        self.screen.blit(scaled_fight, rect)
        
        # draw choose your bird animation same logic as draw fight animation
    def draw_chooseYourBird(self):
        if(not self.choose_bird_anim):
            #dont run function choose bird animation is not true
            return
        if(self.choose_bird_anim_just_start):
            self.choose_bird_anim_just_start = False
            #using just start variable to set starting point of animation for calculation of time
            self.choose_bird_anim_start = pygame.time.get_ticks()
        if(pygame.time.get_ticks() < self.anim_duration + self.choose_bird_anim_start):
            t= (pygame.time.get_ticks() - self.choose_bird_anim_start)/self.anim_duration
            start_scale = 8.0  
            end_scale = 2.0

            
            ease = 1 - math.exp(-17*t)
            scale = start_scale + (end_scale - start_scale)*ease
            
            
        elif(pygame.time.get_ticks() <= self.choose_bird_anim_start + self.anim_duration + 300):
            scale = 2.0
        else:
            self.choose_bird_anim = False
            self.choose_bird_stage = True
            scale = 0
            
        scaled_fight = pygame.transform.smoothscale(self.choose_bird, (self.choose_bird.get_width()*scale, self.choose_bird.get_height()*scale))
        rect = scaled_fight.get_rect(center = self.screen.get_rect().center)
        self.screen.blit(scaled_fight, rect)

    #draw player name' turn animation same logic as choose your bird
    def draw_name(self):
        if(not self.player_anim):
            return
        if(self.player_anim_just_start):
            self.player_anim_just_start = False
            self.player_anim_start = pygame.time.get_ticks()
        if(pygame.time.get_ticks() < self.anim_duration + self.player_anim_start):
            t= (pygame.time.get_ticks() - self.player_anim_start)/self.anim_duration
            start_scale = 8.0 
            end_scale = 2.0

            
            ease = 1 - math.exp(-17*t)
            scale = start_scale + (end_scale - start_scale)*ease
            
            
        elif(pygame.time.get_ticks() <= self.player_anim_start + self.anim_duration + 300):
            scale = 2.0
        else:
            self.player_anim = False
            self.choose_bird_anim = True
            self.choose_bird_anim_just_start = True
            scale = 0
        if(self.currentplayer.isP1):
            player_text = self.player1text
        else:
           player_text = self.player2text
        
        scaled_fight = pygame.transform.smoothscale(player_text, (player_text.get_width()*scale, player_text.get_height()*scale))
        rect = scaled_fight.get_rect(center = self.screen.get_rect().center)
        self.screen.blit(scaled_fight, rect)
        
    #draw end game animation same logic as before
    def end_game(self):
        if(not self.endGame):
            return
        if(self.endGamejustStart):
            self.endGamejustStart = False
            self.endGameStart = pygame.time.get_ticks()
        if(pygame.time.get_ticks() < self.anim_duration + self.endGameStart):
            t= (pygame.time.get_ticks() - self.endGameStart)/self.anim_duration
            start_scale = 8.0 
            end_scale = 3.0

            
            ease = 1 - math.exp(-17*t)
            scale = start_scale + (end_scale - start_scale)*ease
            
            
        elif(pygame.time.get_ticks() <= self.endGameStart + self.anim_duration + 3000):
            scale = 3.0
        else:
            self.endGameforReal = True
            scale = 0
                    
        scaled_game_over = pygame.transform.smoothscale(self.end_game_text, (self.end_game_text.get_width()*scale, self.end_game_text.get_height()*scale))
        rect = scaled_game_over.get_rect(center = self.screen.get_rect().center)
        self.screen.blit(scaled_game_over, rect)
        
    #draw last round animation same logic as before
    def lastround(self):
        if(not self.last_round):
            return
        if(self.last_round_just_start):
            self.last_round_just_start = False
            self.last_round_start = pygame.time.get_ticks()
        if(pygame.time.get_ticks() < self.anim_duration + self.last_round_start):
            t= (pygame.time.get_ticks() - self.last_round_start)/self.anim_duration
            start_scale = 8.0 
            end_scale = 2.0

            
            ease = 1 - math.exp(-17*t)
            scale = start_scale + (end_scale - start_scale)*ease
            
            
        elif(pygame.time.get_ticks() <= self.last_round_start + self.anim_duration + 300):
            scale = 2.0
            
        else:
            self.last_round = False
            self.finishGame = True
            scale = 0
            self.changeTurn()
            
        
        
        scaled_last_round = pygame.transform.smoothscale(self.last_round_text, (self.last_round_text.get_width()*scale, self.last_round_text.get_height()*scale))
        rect1 = scaled_last_round.get_rect(center = self.screen.get_rect().center)
        self.screen.blit(scaled_last_round, rect1)    
    
    
    #function to show the 3 birds to choose from 
    def showBirds(self, player):
        #if the player has no birds then get 3 random birds(not exactly)
        if(len(player.birds) == 0):
            self.makeBirds(player)
        #if player has 2 birds then add one random bird
        elif(len(player.birds) == 2):
            if(player.isP1):
                player.birds.append(self.game.birdsp1[random.randint(0,3)])
            else:
                player.birds.append(self.game.birdsp2[random.randint(0,3)])
        #update the player.bird images and choices rect according to the bird he has and display the images (with the hovering effect)
        for i in range(0,3):
            imagestr = pygame.image.load("images/" + player.birds[i].type +"bird.png").convert_alpha()
            player.bird_images[i] = pygame.transform.smoothscale(imagestr,(screen_width*0.25,(imagestr.get_height()*screen_width*0.25)/ imagestr.get_width()))
            player.bird_choices_rect[i] = pygame.Rect(screen_width*0.05 + i*screen_width*0.35, screen_height*0.3, screen_width*0.25, (imagestr.get_height()*screen_width*0.25)/ imagestr.get_width())  
            if(player.bird_choices_rect[i].collidepoint(pygame.mouse.get_pos())):
                scaled_img = pygame.transform.smoothscale(player.bird_images[i],( int(player.bird_choices_rect[i].width*HOVER_SCALE), int(player.bird_choices_rect[i].height*HOVER_SCALE)))
                scaled_pos = player.bird_choices_rect[i].move((-scaled_img.get_width() + player.bird_images[i].get_width()) // 2,(-scaled_img.get_height() + player.bird_images[i].get_height()) // 2  )
                self.screen.blit(scaled_img, scaled_pos)
            else:
                self.screen.blit(player.bird_images[i], player.bird_choices_rect[i])
       
    #make 3 random birds and add them to player
    #give red bird therefore the player can use the ability from the first turn whenever he want (prevent rng) 
    def makeBirds(self,player):
        num = random.randint(1,3)
        if(player.isP1):
            player.birds.append(self.game.birdsp1[0])
        else:
            player.birds.append(self.game.birdsp2[0])
        for i in range(1,4):
            if not i == num:
                if(player.isP1):
                    player.birds.append(self.game.birdsp1[i])
                else:
                    player.birds.append(self.game.birdsp2[i])  
                           
    #function to change turn of the player and start the player name animation               
    def changeTurn(self):
        if self.game.player2.turnsPlayed == 10:
            #just return if game got over 
            return
        if self.currentplayer.isP1 :
            self.currentplayer = self.game.player2
        else:
            self.currentplayer = self.game.player1
        self.player_anim = True
        self.player_anim_just_start = True
    
    #update the number of rounds played 
    def update_game_info(self):
        self.round_text = self.render_text_with_outline(f"Round \n     {min(self.game.player2.turnsPlayed + 1, 10)}", INLINE_COLOR, OUTLINE_COLOR, 6)
        self.round_text = pygame.transform.smoothscale(self.round_text, (self.round_text.get_width()*1.5,self.round_text.get_height()*1.5) )
    
    #draw the no of rounds
    def draw_game_info(self):
        self.screen.blit(self.round_text, (screen_width * 0.5 - self.round_text.get_width()*0.5, screen_height * 0.03))
    
    # draw the ability button with a rotating effect if hovered upon    
    def drawAbility(self):
        # only draw it if its available
        if(self.revolver1_active):
            mouse_pos = pygame.mouse.get_pos()
            if self.revolverAbilityp1Rect.collidepoint(mouse_pos):
                angle = pygame.time.get_ticks()/2.5
                scaled_ability = pygame.transform.rotate(self.revolverAbilityp1, angle)
                scaled_pos = self.revolverAbilityp1Rect.move((-scaled_ability.get_width() + self.revolverAbilityp1Rect.width) // 2,(-scaled_ability.get_height() + self.revolverAbilityp1Rect.height) // 2  )
                self.screen.blit(scaled_ability, scaled_pos)
            else:
                self.revolverAbilityp1 = pygame.transform.smoothscale(self.revolverAbilityp1, (screen_width*0.1, screen_height*0.1))
                self.screen.blit(self.revolverAbilityp1, self.revolverAbilityp1Rect)
        
    #Function for using the ability
    def useAbility(self, screen):
        #if abillity is activated and the bird is flying 
        if(self.revolver1_ability_active and self.flying_bird_stage):
            
            #the bird will be rotating otherwise ability to easy to hit
            if self.currentplayer.isP1 :
                self.bird_in_action.angle += math.radians(5)
            else:
                self.bird_in_action.angle -= math.radians(5)
                
            #set angle and position of bird 
            start_pos = self.bird_in_action.position
            angle_rad = self.bird_in_action.angle
            #calculate direction in which the bird is facing 
            direction = pygame.math.Vector2(math.cos(angle_rad), -math.sin(angle_rad))
            if(not self.currentplayer.isP1):
                direction = -direction
                #opposite direction if player 2
            current_pos = pygame.math.Vector2(start_pos)
            total_length = screen_width #length of the line that shows path of bullet 
            
            # launch bullet when space key is pressed 
            keys = pygame.key.get_pressed()
            if(keys[pygame.K_SPACE] and not self.bullet):
                self.bullet = Bullet(self.bird_in_action.position, direction)
                self.game.audio.play_sfx("audio/revolverShoot.mp3")
                
            #if bullet exist draw and update it     
            if(self.bullet):
                self.bullet.draw(screen)
                self.bullet.update()
                
            #draw the dotted line that shows path of bullet 
            while total_length > 0:
                end_pos = current_pos + direction * 5
                pygame.draw.line(screen, (255,0,0), current_pos, end_pos, 4)
                current_pos = end_pos
                total_length -= 5
                if total_length > 0:
                    current_pos += direction * 5
                    total_length -= 5
              
            

        
