# Import the library
import os
import json
import pygame
import random as rand

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, '..', 'data', 'highscore.json')

os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)

with open(DATA_PATH, "r") as f:
    data = json.load(f)

def draw_floor():
    screen.blit(scaled_bg_floor, (floor_x, Window_height*.9))
    screen.blit(scaled_bg_floor, (floor_x + 560, Window_height*.9))

def draw_background():
    screen.blit(scaled_bg_surface, (background_x, 0))
    screen.blit(scaled_bg_surface, (background_x + 1500, 0))
    
def draw_bird():
    screen.blit(scaled_bird_surface, (bird_x, bird_y))
    pygame.draw.rect(screen, (255, 0, 0), bird_rect, 2) # Presents the birds hitbox

# Take in one of the pipe values, as an argument and paste into respective blit
def spawn_pipe(): # Will be used for loading in different pipes from an array
    random_choice = rand.choice(pipe_height) #.5 used for debugging
    pipe_peak = (Window_height*random_choice) # Instead of using set values multiply random value by screen size so its scalable for all window sizes
    # print(pipe_peak) # Debugger
    bot_img = change_img(bottom_bag, pipe_peak , 0)
    bot_pipe = bot_img.get_rect(topleft = (Window_width, pipe_peak))

    top_img = change_img(top_car, (pipe_peak-pipe_gap), 1)
    top_pipe = top_img.get_rect(topleft = (Window_width, 0))
    tops_bottom = top_pipe.bottom

    top_pipe_scaled = change_img(top_car, (tops_bottom-pipe_gap), 1)
    top_pipe_rect = top_pipe_scaled.get_rect(topleft = (Window_width, 0))
    return bot_pipe, top_pipe_rect

def change_img(pipe_image, peak_height, istop): # Scale the image size to fit for the pipes
    if istop == 0:
        size_of_pipe = (Window_height-peak_height)
    else:
        size_of_pipe = (peak_height)
    new_size = pygame.transform.scale(pipe_image, (Window_width*.2, size_of_pipe))
    return new_size

def update_pipes(pipes):
    for pipe in pipes:
        pipe.centerx -= pipe_speed
    return pipes

def update_background():
    global floor_x, background_x
    background_x -= .5
    if background_x <= - 1500:
        background_x = 0

    floor_x -= 1.2
    if floor_x <= -560:
        floor_x = 0

def draw_pipes(pipes):
    for i, pipe in enumerate(pipes):
        random_top = rand.choice(top_pipes) # Used later to randomise the pipes
        random_bot = rand.choice(bottom_pipes) # Used later to randomise the pipes
        # print(type(pipe), pipe)
        if i % 2 == 0:
            peak_height = pipe.top
            new_size = change_img(bottom_bag, peak_height, 0)
        else:
            peak_height = pipe.bottom
            new_size = pygame.transform.scale(top_car, (Window_width*.2, peak_height))

        screen.blit(new_size, pipe)
        # pygame.draw.rect(screen, (255,0 ,0), pipe, 2)

def detect_collision(pipes, bird, on_screen):
    global bird_lives
    if (bird_rect.y+bird_size) > Window_height*.9:
        print("I HAVE FALLEN")
        bird_lives = 0

    for i, pipe in enumerate(pipes):
        if pygame.Rect.colliderect(pipe, bird):
            hit_sfx.play()
            print("I have been struck with the might of a thousand blows", pipe)
            if pipe.top == 0:
                pipes.pop(i)
                pipes.pop(i-1)
            else:
                pipes.pop(i+1)
                pipes.pop(i)
            bird_lives -= 1
            # print("Bird has lost a life :", bird_lives, "Left")
            continue
        if on_screen:
            if i % 2 == 1:
                if bird.right > pipe.left:
                    bird_attacked.play()
                    pipes.pop(i)
                    pipes.pop(i-1)
                    bird_lives -= 1
                    print("Damaged by skybox")

def add_point(pipes, bird):
    global points
    for i, pipe in enumerate(pipes):
        if i % 2 == 1: # Only read when top pipe is detected so it does not effect the next set of pipes
            if bird.centerx > pipe.centerx:
                point_add_sfx.play()
                pipes.pop(i)
                pipes.pop(i-1)
                points += 1
                print("Current Points : ", points)

def display_score(points):
    score_surface = font.render("Score", True, (255, 255, 255))
    score_rect = score_surface.get_rect(center = (Window_width*.5, Window_height*.05 ))
    point_surface = font.render(str(int(points)), True, (255, 255, 255))
    point_rect = point_surface.get_rect(center = (Window_width*.5, Window_height*.1))
    screen.blit(score_surface, score_rect)
    screen.blit(point_surface, point_rect)

def display_lives(lives):
    lives_surface = font.render("Lives", True, (255, 255, 255))
    lives_rect = lives_surface.get_rect(center = (Window_width*.15, Window_height*.05))
    lives_count_surface = font.render(str(int(lives)), True, (255, 255, 255))
    lives_count_rect = lives_count_surface.get_rect(center = (Window_width*.15, Window_height*.1))
    screen.blit(lives_surface, lives_rect)
    screen.blit(lives_count_surface, lives_count_rect)

def kill_bird():
    print("Bird is now dead")
    lose_sfx.play()
    global playing, points, highest_score
    if points > highest_score:
        highest_score = points
        
        # Uncomment when uploading
        # data["highscore"] = highest_score
        
        # with open(DATA_PATH, "w") as f:
        #     json.dump(data, f, indent=4)
    playing = False

def bird_onscreen(): # Function should be used 
    if bird_rect.bottom < 0:
        warning_text = font.render("Return to screen", True, (255, 0, 0))
        warning_rect = warning_text.get_rect(center = (Window_width*.5, Window_height*.5))
        screen.blit(warning_text, warning_rect)
        return True

def show_menu(): # Gets called at the start of the game on run, then after the bird dies
    highest_score_surface = font.render("High Score", True, (255, 255, 255))
    highest_score_rect = highest_score_surface.get_rect(center = (Window_width*.5, Window_height*.8))
    high_score_num = font.render(str(int(highest_score)), True, (255, 255, 255))
    high_score_rect = high_score_num.get_rect(center = (Window_width*.5, Window_height*.85))
    play_text_surface = font.render("Press Space to start", True, (255, 255, 255))
    play_text_rect = play_text_surface.get_rect(center = (Window_width*.5, Window_height*.5))
    screen.blit(highest_score_surface, highest_score_rect)
    screen.blit(high_score_num, high_score_rect)
    screen.blit(play_text_surface, play_text_rect)

def start_game(): # Set variables, empty out the pipes array, resets bird position and current points
    global points, bird_x, bird_y, bird_lives, bird_speed
    bird_speed = 0
    bird_x, bird_y = bird_starting_pos
    points = 0
    pipes_array.clear()
    bird_lives = 3

# Initialise the libray
pygame.init()

font = pygame.font.Font('FloppyBird/assets/FlappyBird.ttf', 40)
# Define the screens size
# Get the relative size of the screen
screen_size = pygame.display.get_desktop_sizes()
# Returns value as a tuple

# Multiply the value from the tuple, this will be the screen size
Window_width = screen_size[0][0]*0.3 # 560 Original Value
Window_height = screen_size[0][1]*0.85 # 960 Original Value

clock = pygame.time.Clock()

# In game variables
bird_lives = 3 # Amount of hits bird can take before the game ends
max_gravity = 4.0 # Value for the gravity on the bird
gravity = 0.25
points = 0
highest_score = data.get("highscore", 0)

# Surface for the bird
bird_surface = pygame.image.load('FloppyBird/assets/Bird.png')

bird_size = Window_width*0.15 # 120 Original Value

bird_x = (Window_width/2)-(bird_size/2)
bird_y = (Window_height/2)-(bird_size/2)
bird_speed = 0 # Birds movement speed
bird_movement_speed = 2
bird_starting_pos = (bird_x, bird_y)

scaled_bird_surface = pygame.transform.scale(bird_surface, (bird_size, bird_size))

# Background surface for the game
bg_surface = pygame.image.load('FloppyBird/assets/bg_garbage.jpg')

# Scales the image
scaled_bg_surface = pygame.transform.scale(bg_surface, (1500, Window_height))

# Holds the x value for the background
background_x = 0

bg_floor = pygame.image.load('FloppyBird/assets/bg_swamp_water.jpg')

scaled_bg_floor = pygame.transform.scale(bg_floor, (560, 100))

floor_x = 0

# Pipe assets
car = pygame.image.load('FloppyBird/assets/pipe_broken_car.jpg')
garbage_bag = pygame.image.load('FloppyBird/assets/pipe_garbage_bag.jpg')
plastic = pygame.image.load('FloppyBird/assets/pipe_pastic.jpg')

pipe_width = Window_width*.15
width_scaled_car = pygame.transform.scale(car, (200, pipe_width))
bottom_bag = pygame.transform.scale(garbage_bag, (pipe_width, 200))
bottom_plastic = pygame.transform.scale(plastic, (pipe_width, 200))

bottom_car = pygame.transform.rotate(width_scaled_car, 270)
top_car = pygame.transform.rotate(width_scaled_car, 90)
top_bag = pygame.transform.rotate(bottom_bag, 180)
top_plastic = pygame.transform.rotate(bottom_plastic, 180)

top_size = 200 # Size changeable for top pipes
bottom_size = 200 # Size changeable for bottom pipes
pipe_x = Window_width # Starting position should be at the end
pipe_gap = (Window_height*.15) # .5 used for debugging .15 actual
# Array to hold the jpg's
top_pipes = [top_car, top_bag, top_plastic]
bottom_pipes = [bottom_car, bottom_bag, bottom_plastic]

pipes_array = []

spawnpipe = pygame.USEREVENT
pygame.time.set_timer(spawnpipe, 1600)
pipe_height = [.4, .5, .6, .7, .8]
pipe_speed = 5


# Displays the actual window for the game
screen = pygame.display.set_mode((Window_width, Window_height))

# Variable to keep the while loop running
menu= True
inplay = False
playing = False

# Sound Assets
jump_sfx = pygame.mixer.Sound("FloppyBird/assets/sounds/jump.mp3")
hit_sfx = pygame.mixer.Sound("FloppyBird/assets/sounds/hit.mp3")
lose_sfx = pygame.mixer.Sound("FloppyBird/assets/sounds/error.mp3")
point_add_sfx = pygame.mixer.Sound("FloppyBird/assets/sounds/point.mp3")
bird_attacked = pygame.mixer.Sound("FloppyBird/assets/sounds/bird_attack.mp3")

while menu:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            # Sets the running variable to false terminating the loop
            menu = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and playing == False:
                print("Game is starting")
                start_game()
                playing = True
            if event.key == pygame.K_ESCAPE:
                    # print("Pipe rect: ", pipes_array)
                    # print("Bird rect: ",bird_rect)
                    # print("Window Height", Window_height)
                    bird_lives = 0
                    menu = False
    
    while playing:
        # Used for checking which key has been pressed
        key_p = pygame.key.get_pressed()

        if key_p[pygame.K_a]: # Make bird go left q:
            if bird_rect.left > 0:
                bird_x -= bird_movement_speed
                bird_rect.x -= bird_movement_speed
        if key_p[pygame.K_d]: # Make bird go right :p
            if bird_rect.right < Window_width:
                bird_x += bird_movement_speed
                bird_rect.x += bird_movement_speed

        # Event handler for the game
        for event in pygame.event.get():
            # When the X in the window is clicked this will run
            if event.type == pygame.QUIT:
                # Sets the running variable to false terminating the loop
                playing = False
                menu = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    jump_sfx.play()
                    bird_speed = 0
                    bird_speed -= Window_height*0.01 # Make the jump power relative to the screen size
                    # print("Bird has jumped")
            if event.type == pygame.K_ESCAPE:
                playing = False
            if event.type == spawnpipe:
                pipes_array.extend(spawn_pipe())
                # print(pipes_array)

        if bird_speed < 10: # Limits how fast bird falls
            bird_speed += gravity

        bird_y += bird_speed
        bird_rect = scaled_bird_surface.get_rect(topleft = (bird_x, bird_y))
        
        update_background()
        draw_background()
        
        pipe_list = update_pipes(pipes_array)
        draw_pipes(pipe_list)
        
        draw_floor()
        draw_bird()

        is_bird_here = bird_onscreen()
        detect_collision(pipes_array, bird_rect, is_bird_here)
        add_point(pipes_array, bird_rect)
        
        display_score(points)
        display_lives(bird_lives)
        
        if bird_lives == 0:
            kill_bird()
        
        pygame.display.update()
        clock.tick(60)

    update_background()
    draw_background()
    draw_floor()
    show_menu()
    
    pygame.display.update()
    clock.tick(60)

# Quits the program
pygame.quit()