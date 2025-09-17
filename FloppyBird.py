# Import the library
import pygame

def draw_floor():
    screen.blit(scaled_bg_floor, (floor_x, Window_height*.9))
    screen.blit(scaled_bg_floor, (floor_x + 560, Window_height*.9))

def draw_background():
    screen.blit(scaled_bg_surface, (background_x, 0))
    screen.blit(scaled_bg_surface, (background_x + 1500, 0))

class bird(): # Probaly make as a class later
    def __init__(self):
        self.gravity = gravity
        self.points = points
        
    def updateColision():
        bird_rect = scaled_bird_surface.get_rect(topleft = ((Window_width/2)-(bird_size/2) , (Window_height/2)-(bird_size/2)))
    
    def jump():
        bird_y -= 250
# Initialise the libray
pygame.init()

# Define the screens size
# Get the relative size of the screen
screen_size = pygame.display.get_desktop_sizes()
# Returns value as a tuple

# Multiply the value from the tuple, this will be the screen size
Window_width = screen_size[0][0]*0.3# 560 Original Value
Window_height = screen_size[0][1]*0.85# 960 Original Value

# print(screen_size[0][0])
# clock_tick = 9000 Funny Haha joke
clock = pygame.time.Clock()

# In game variables
max_gravity = 4.0
gravity = 0.25
points = 0
can_press = True

# Surface for the bird
bird_surface = pygame.image.load('FloppyBird/assets/Bird.png')

bird_size = Window_width*0.3 # 120 Original Value

bird_x = (Window_width/2)-(bird_size/2)
bird_y = (Window_height/2)-(bird_size/2)
bird_speed = 0 # Birds movement speed

scaled_bird_surface = pygame.transform.scale(bird_surface, (bird_size, bird_size))

bird_rect = scaled_bird_surface.get_rect(topleft = ((Window_width/2)-(bird_size/2) , (Window_height/2)-(bird_size/2)))

# Background surface for the game
bg_surface = pygame.image.load('FloppyBird/assets/bg_garbage.jpg')

# Scales the image
scaled_bg_surface = pygame.transform.scale(bg_surface, (1500, Window_height))

# Holds the x value for the background
background_x = 0

bg_floor = pygame.image.load('FloppyBird/assets/bg_swamp_water.jpg')

scaled_bg_floor = pygame.transform.scale(bg_floor, (560, 100))

floor_x = 0

# Displays the actual window for the game
screen = pygame.display.set_mode((Window_width, Window_height))

# Rect(x, y, width, height)

player_1 = bird()
# Variable to keep the while loop running
running = True

while running:
    # print(bird_y)

    # Used for checking which key has been pressed
    key_p = pygame.key.get_pressed()

    # If the spacebar has been pressed this will move it up the y axis move_ip(x, y)
    # if key_p[pygame.K_SPACE]:
    #     bird_speed = 0
    #     bird_speed -= 12
    #     print("Player action has been started")
    #     # while gravity > -15:
    #     # for i in range(500):
    #     #     # print("Loaded", gravity)
    #     #     bird_y -= 0.1
    #     # print("Player action has been pressed")
    #     # print("Bird y : ", bird_y)
    #     gravity = 0.25
    #     # can_press = False

    # Event handler for the game
    for event in pygame.event.get():
        # When the X in the window is clicked this will run
        if event.type == pygame.QUIT:
            # Sets the running variable to false terminating the loop
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                bird_speed = 0
                bird_speed -= 12

    if bird_speed < 10:
        bird_speed += gravity

    bird_y += bird_speed
    background_x -= .5
    draw_background()
    if background_x <= - 1500:
        background_x = 0
        # print('Time is accelerating') Funny Haha Joke
        # clock_tick += 500 

    screen.blit(scaled_bird_surface, (bird_x, bird_y))

    floor_x -= 1.2
    draw_floor()
    if floor_x <= -560:
        floor_x = 0

    pygame.display.update()
    clock.tick(60)

# Quits the program
pygame.quit()