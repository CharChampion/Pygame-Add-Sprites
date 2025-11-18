import pygame
pygame.init()

screen = pygame.display.set_mode((600,400))
pygame.display.set_caption("Add Sprites")
White = (255,255,255)
Blue = (0,150,255)
Red = (255,0,0)
Green = (0,255,0)
Black = (0,0,0)

class players(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((100,50))
        self.image.fill(Black)
        self.rect = self.image.get_rect(center = (300,200))
        self.speed = 7
    def update(self, keys):
        if keys[pygame.K_LEFT]:
            self.rect.x-=self.speed
        if keys[pygame.K_RIGHT]:
            self.rect.x+=self.speed
        if keys[pygame.K_UP]:
            self.rect.y-=self.speed
        if keys[pygame.K_DOWN]:
            self.rect.y+=self.speed
        border_touch = (self.rect.left<=0 or self.rect.right>=600 or self.rect.top <=0 or self.rect.bottom>=400)
        
        if border_touch:
            self.image.fill(Red)
        else:
            self.image.fill(Black)
        

player = players()
players_group = pygame.sprite.Group(player)
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    keys = pygame.key.get_pressed()
    player.update(keys)
    screen.fill(White)
    players_group.draw(screen)
    pygame.display.flip()
    clock.tick(60)


