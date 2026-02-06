import pygame 

class Sprite1(pygame.sprite.Sprite):
    def __init__(self, x, y):
       # calls sprite constructor
        super().__init__() 

        #Load image 
        self.image = pygame.image.load("images.jpg").convert_alpha()

        #size 
        # self.image = pygame.transform.scale(self.image, (width, height))

        # dimentions 
        self.rect = self.image.get_rect()

        #position 
        self.rect.x = x 
        self.rect.y = y 
    def update(self):
        pass 

