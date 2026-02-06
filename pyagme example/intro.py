import pygame
import sprite

#setup 
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)
all_sprites_list = pygame.sprite.Group() # for custom sprite 

while running:
    # "X" quit event 
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # fills screen
    screen.fill("black")

    pygame.draw.circle(screen, "white", player_pos, 40)

    my_player = sprite.Sprite1(100,100)
    all_sprites_list.add(my_player)

    # adds movement to the game, based off of key press the cirle will move
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos.y -= 300 * dt
    if keys[pygame.K_s]:
        player_pos.y += 300 * dt
    if keys[pygame.K_a]:
        player_pos.x -= 300 * dt
    if keys[pygame.K_d]:
        player_pos.x += 300 * dt
    
    # puts the code on the display
    pygame.display.flip()
    
    #sets it to 60fps
    dt = clock.tick(60) / 1000

pygame.quit()

# if there is enough time have everyone plan the game that they would like to create and start designing their own sprites