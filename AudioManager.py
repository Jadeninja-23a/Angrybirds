import pygame
#importss 
class AudioManager:
    def __init__(self):
        #initializing the class
        #making a mixer for music and setting default music and sfx volumes
        pygame.mixer.init()
        self.current_track = None
        self.volume = 0.5
        self.sfx_volume =0.8
        pygame.mixer.music.set_volume(self.volume)

    def play_music(self, path, loop=True):
        #play music from the current class in a loop
        if self.current_track != path:
            pygame.mixer.music.load(path)
            pygame.mixer.music.play(-1 if loop else 0)
            self.current_track = path

    def stop_music(self):
        #stop music 
        pygame.mixer.music.stop()
        self.current_track = None

    def set_music_volume(self, volume):
        #set music volume
        self.volume = max(0.0, min(1.0, volume))
        pygame.mixer.music.set_volume(self.volume)

    def pause(self):
        #pause 
        pygame.mixer.music.pause()

    def unpause(self):
        #unpause 
        pygame.mixer.music.unpause()
        
    def play_sfx(self, file = "audio/sfx.wav"):
        #play sfx effect default being button click
        sound = pygame.mixer.Sound(file)
        sound.set_volume(self.sfx_volume)
        sound.play()
        
    
    def set_sfx_volume(self, volume):
        #set sfx volume 
        self.sfx_volume = max(0.0, min(1.0 , volume))
