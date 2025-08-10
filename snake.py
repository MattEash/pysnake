import pygame
import sys
import random

pygame.init()

# Set up the game window
width, height = 600, 400
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption('Snake Game')


# Set up the clock (for controlling game frame rate)
clock = pygame.time.Clock()

# Set Snake Postion & Size
snake_pos = [100, 50] # x , y coordinates
snake_size = 10 # width and height of the snake block
direction = "RIGHT" #starting direction
snake_body = [[100, 50]] # list of snake blocks, starts with one block
#creates food item
food_pos = [random.randrange(1, (width // snake_size)) * snake_size, random.randrange(1, (height // snake_size))* snake_size]

food_spawn = True
score = 0
# Main game loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        direction = 'UP'
    elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
        direction = "DOWN"
    elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
        direction = "LEFT"
    elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        direction = "RIGHT"
    # Makes the game screen black
    screen.fill((0,0,0))


    #Updates the snakes direction
    if direction == 'UP':
        new_head = [snake_body[0][0], snake_body[0][1] - snake_size]
    elif direction == 'DOWN':
        new_head = [snake_body[0][0], snake_body[0][1] + snake_size]
    elif direction == 'LEFT':
        new_head = [snake_body[0][0] - snake_size, snake_body[0][1]]
    elif direction == 'RIGHT':
        new_head = [snake_body[0][0] + snake_size, snake_body[0][1]]

    snake_body.insert(0, new_head)

    if snake_body[0] == food_pos:
        score += 1
        food_spawn = False
    else:
        snake_body.pop() # removes last block if no food eaten

    if not food_spawn:
        food_pos = [random.randrange(1, (width // snake_size))* snake_size, random.randrange(1, (height // snake_size))* snake_size]

    food_spawn = True
    
    # Check if snake hits boundaries
    if (snake_body[0][0]< 0 or snake_body[0][0] > width - snake_size or snake_body[0][1] < 0 or snake_body[0][1] > height - snake_size):
        pygame.quit()
        sys.exit()
    
    # CHeck if snake hits itself
    for block in snake_body[1:]:
        if snake_body[0] == block:
            pygame.quit()
            sys.exit()


    # Draw the sanke on the game screen as a green rectangle
    for block in snake_body:
        pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(block[0], block[1], snake_size, snake_size))
    pygame.draw.rect(screen, (255, 0, 0), pygame.Rect(food_pos[0], food_pos[1], snake_size, snake_size))

    font = pygame.font.SysFont('arial', 25 )
    score_surface = font.render(f'Score: {score}', True, (255,255,255))
    screen.blit(score_surface, (10, 10))

    # Update the game screen 
    pygame.display.flip()

    # Sets gaem frame rate (frame per second)
    clock.tick(30)
    