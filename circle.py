import pygame
pygame.init()
screen = pygame.display.set_mode((500,500))
done = False
while not done :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.draw.circle(screen,(25,50,75),(300,300),50)
    pygame.draw.circle(screen,(45,67,36),(100,100),50,3)
    pygame.display.flip()