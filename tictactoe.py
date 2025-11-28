import pygame
from pygame.locals import *

pygame.init()

screen_width = 300
screen_height= 300
screen = pygame.display.set_mode((screen_width,screen_height))

pygame.display.set_caption('tic tac toe')

line_width= 5
markers = []
clicked = False
pos = []
player = 1
game_over = False
winner = None
draw= False
blue = (0,0,255)
green = (0,255,0)
font = pygame.font.SysFont(None,40)
again_rect=pygame.Rect(screen_width//2-80,screen_height//2,160,50)
x_img = pygame.image.load('assets/x_image.jpg')
o_img = pygame.image.load('assets/y_image.jpg')
player_btn_rect = pygame.Rect(screen_width//2 - 125, screen_height//2 - 90, 250, 50)
draw_btn_rect = pygame.Rect(screen_width//2 - 125, screen_height//2 - 90, 250, 50)
again_rect = pygame.Rect(screen_width//2 - 100, screen_height//2, 200, 40)

x_img = pygame.transform.scale(x_img, (90,90))
o_img = pygame.transform.scale(o_img, (90,90))
# --- Load Custom Buttons ---
btn_player1 = pygame.image.load('assets/player1_win.png')
btn_player2 = pygame.image.load('assets/player2_win.png')
btn_draw = pygame.image.load('assets/draw.png')
btn_again = pygame.image.load('assets/play_again.png')

# Scale buttons (adjust if you want)
btn_player1 = pygame.transform.scale(btn_player1, (250, 50))
btn_player2 = pygame.transform.scale(btn_player2, (250, 50))
btn_draw = pygame.transform.scale(btn_draw, (250, 50))
btn_again = pygame.transform.scale(btn_again, (200, 40))

def draw_grid():
    #bg = ( 255,255,200)
    bg = (0,0,0)
    grid = ( 50, 50, 50)
    screen.fill(bg)
    for x in range (1,3):
        pygame.draw.line(screen, grid, (0, x * 100), (screen_width, x * 100), line_width )
        pygame.draw.line(screen, grid, (x*100,0), (x*100,screen_height), line_width )
        
for x in range(3): 
    row = [0]*3
    markers.append(row)
        
def draw_markers():
    x_pos = 0
    for x in markers:
        y_pos = 0
        for y in x:
            if y == 1:
                screen.blit(x_img, (x_pos * 100 +5, y_pos * 100+5))  # Display the X image
            if y == -1:
                screen.blit(o_img, (x_pos * 100+ 5, y_pos * 100+5))  # Display the O image
            y_pos += 1
        x_pos += 1        
    
def check_winner():
    global winner
    global game_over
    global draw
  
    y_pos = 0
    for x in markers:                      #check columns
        if sum(x) == 3:
            winner = 1
            game_over = True  
        if sum(x) == -3:
            winner = 2
            game_over = True        
        if markers[0][y_pos] + markers[1][y_pos] + markers[2][y_pos] == 3: #check rows
            winner = 1
            game_over = True
        if markers[0][y_pos] + markers[1][y_pos] + markers[2][y_pos] == -3:    
            winner = 2
            game_over = True
        y_pos += 1
    if markers[0][0] + markers[1][1] + markers[2][2] == 3 or markers[2][0] + markers[1][1] + markers[0][2] == 3:
        winner = 1
        game_over = True
    if markers[0][0] + markers[1][1] + markers[2][2] == -3 or markers[2][0] + markers[1][1] + markers[0][2] == -3:
        winner = 2
        game_over = True    
    if not any(0 in row for row in markers) and not winner:
        draw = True
        game_over = True

def draw_winner(winner):
    # dark transparent overlay
    overlay = pygame.Surface((screen_width, screen_height))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    # Winner/Draw button
    if draw:
        screen.blit(btn_draw, (player_btn_rect.x, player_btn_rect.y))
    elif winner == 1:
        screen.blit(btn_player1, (player_btn_rect.x, player_btn_rect.y))
    elif winner == 2:
        screen.blit(btn_player2, (player_btn_rect.x, player_btn_rect.y))

             
              # --- Play Again button ---
    if hover_again:
                  # Slightly brighter when hovered
        bright = pygame.transform.scale(btn_again, (210, 45))
        screen.blit(bright, (again_rect.x - 5, again_rect.y - 5))
    else:
        screen.blit(btn_again, (again_rect.x, again_rect.y))

       
run = True
while run:

    draw_grid()
    draw_markers()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        #  During gameplay
        if not game_over:
            if event.type == pygame.MOUSEBUTTONDOWN and not clicked:
                clicked = True

            if event.type == pygame.MOUSEBUTTONUP and clicked:
                clicked = False
                pos = pygame.mouse.get_pos()
                cell_x = pos[0] // 100
                cell_y = pos[1] // 100

                if markers[cell_x][cell_y] == 0:
                    markers[cell_x][cell_y] = player
                    player *= -1
                    check_winner()

        # After game ends: Winner/Draw screen 
        else:
            if event.type == pygame.MOUSEBUTTONDOWN and not clicked:
                clicked = True

            if event.type == pygame.MOUSEBUTTONUP and clicked:
                clicked = False
                pos = pygame.mouse.get_pos()

                # Play Again button click
                if again_rect.collidepoint(pos):
                    markers = [[0,0,0],[0,0,0],[0,0,0]]
                    winner = None
                    player = 1
                    game_over = False
                    draw = False

    # Draw winner overlay after checking winner
    if game_over:
        hover_again = False
        mouse_pos = pygame.mouse.get_pos()
        if again_rect.collidepoint(mouse_pos):
            hover_again = True

        draw_winner(winner)

    pygame.display.update()

pygame.quit()

