import pygame #needed for graphics
import random #needed to randomize pattern
import math #needed for collision function
import winsound #needed for beeps

pygame.init()#initializes pygame
pygame.display.set_caption("Simon!") #sets the window title
screen = pygame.display.set_mode((800,800)) #creates game screen

#game variables
xpos = 0
ypos = 0
mousepos = (xpos, ypos) #variable mousepos stores two numbers in a tuple
hasclicked = False #this will be used for user input
pattern = [] #holds random machine generated pattern
playerpattern = [] #this will eventually hold player pattern
playerturn = True #keeps track of whos turn it is
pi = 3.1415
ded = False #if player clicks wrong pattern game/everything resets


#draw everything first so it doesnt appear one at a time
pygame.draw.arc(screen, (155, 0, 0), (200, 200, 400, 400), pi / 2, pi, 100)
pygame.draw.arc(screen, (0, 155, 0), (200, 200, 400, 400), pi, (3*pi/2), 100)
pygame.draw.arc(screen, (0, 0, 155), (200, 200, 400, 400), 3*pi/2, 2*pi, 100)
pygame.draw.arc(screen, (139, 128, 0), (200, 200, 400, 400), pi*2, pi/2, 100)
#more colors go here
pygame.display.flip()





#gameloop-------------------------------------------------------------------
while True:
    
    
    event = pygame.event.wait() #event queue
    import pygame #needed for graphics
import random #needed to randomize pattern
import math #needed for collision function
import winsound #needed for beeps

pygame.init()#initializes pygame
pygame.display.set_caption("Simon!") #sets the window title
screen = pygame.display.set_mode((800,800)) #creates game screen

#game variables
xpos = 0
ypos = 0
mousepos = (xpos, ypos) #variable mousepos stores two numbers in a tuple
hasclicked = False #this will be used for user input
pattern = [] #holds random machine generated pattern
playerpattern = [] #this will eventually hold player pattern
playerturn = True #keeps track of whos turn it is
pi = 3.1415
ded = False #if player clicks wrong pattern game/everything resets


#draw everything first so it doesnt appear one at a time
pygame.draw.arc(screen, (155, 0, 0), (200, 200, 400, 400), pi / 2, pi, 100)
pygame.draw.arc(screen, (0, 155, 0), (200, 200, 400, 400), pi, (3*pi/2), 100)
pygame.draw.arc(screen, (0, 0, 155), (200, 200, 400, 400), 3*pi/2, 2*pi, 100)
pygame.draw.arc(screen, (139, 128, 0), (200, 200, 400, 400), pi*2, pi/2, 100)
#more colors go here
pygame.display.flip()
    #input section----------------------------------------------------------
    if event.type == pygame.QUIT: #close game window
        break
    
    
    if event.type == pygame.MOUSEBUTTONDOWN:
        hasclicked = True
        print("click")
        
        
    if event.type == pygame.MOUSEBUTTONUP:
        hasclicked = False
        
        
    if event.type == pygame.MOUSEMOTION:
        mousepos = event.pos
        
        
        
    #render section--------------------------------------------------------
        
    #game board
    pygame.draw.arc(screen, (155, 0, 0), (200, 200, 400, 400), pi / 2, pi, 100)
    pygame.draw.arc(screen, (0, 155, 0), (200, 200, 400, 400), pi, (3*pi/2), 100)
    pygame.draw.arc(screen, (0, 0, 155), (200, 200, 400, 400), 3*pi/2, 2*pi, 100)
    pygame.draw.arc(screen, (139, 128, 0), (200, 200, 400, 400), pi*2, pi/2, 100)
    
    pygame.display.flip()
        
    #update section---------------------------------------------------------
        

pattern.append(random.randrange(0, 4)) #push a new value into the pattern list

#play computer pattern
for i in range(len(pattern)):
        if pattern[i] == 0: #red
            #briefly draw brighter color
            pygame.draw.arc(screen, (255,0,0), (200,200,400,400), pi/2, pi, 100)
            pygame.display.flip()
            winsound.Beep(440,500) #each button will have a different pitched beep

        elif pattern[i] == 1: #GREEN
            #briefly draw brighter green
            pygame.draw.arc(screen, (0,255,0), (200,200,400,400), pi, (3*pi/2), 100)
            pygame.display.flip()
            winsound.Beep(640,500) #each button will have a different pitched beep

        elif pattern[i] == 2: #BLUE
            #briefly draw brighter blue
            pygame.draw.arc(screen, (0, 0, 255), (200, 200, 400, 400), 3*pi/2, 2*pi, 100)
            pygame.display.flip()
            winsound.Beep(840,500) #each button will have a different pitched beep


        elif pattern[i] == 3: #Yellow
            #briefly draw brighter yellow
            pygame.draw.arc(screen, (255, 255, 0), (200, 200, 400, 400), pi*2, pi/2, 100)
            pygame.display.flip()
            winsound.Beep(240,500) #each button will have a different pitched beep


#redraw board after every beep
pygame.draw.arc(screen, (155, 0, 0), (200, 200, 400, 400), pi / 2, pi, 100)
pygame.draw.arc(screen, (0, 155, 0), (200, 200, 400, 400), pi, (3*pi/2), 100)
pygame.draw.arc(screen, (0, 0, 155), (200, 200, 400, 400), 3*pi/2, 2*pi, 100)
pygame.draw.arc(screen, (139, 128, 0), (200, 200, 400, 400), pi*2, pi/2, 100)
pygame.display.flip()
pygame.time.wait(800)
        
pygame.quit()
        
   
