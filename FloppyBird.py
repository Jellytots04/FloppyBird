# Import the library
import pygame

# Initialise the libray
pygame.init()

# Define the screens size
Window_width = 560
Window_height = 960

# Displays the actual window for the game
screen = pygame.display.set_mode((Window_width, Window_height))

# Rect(x, y, width, height)
player = pygame.Rect((300 , 250, 50, 50))

# Variable to keep the while loop running
running = True

while running:

    # Constantly Refresh the screen
    screen.fill((0,0,0))

    # Draws the rectangle onto the screen rect(screen / window name, color (Here I used RGB), rectangle itself .i.e player variable)
    pygame.draw.rect(screen, (255, 0 ,0), player)

    # Used for checking which key has been pressed
    key = pygame.key.get_pressed()

    # If the spacebar has been pressed this will move it up the y axis move_ip(x, y)
    if key[pygame.K_SPACE]:
        player.move_ip(0, -1)

    # Event handler for the game
    for event in pygame.event.get():
        # When the X in the window is clicked this will run
        if event.type == pygame.QUIT:
            # Sets the running variable to false terminating the loop
            running = False

    pygame.display.update()

# Quits the program
pygame.quit()

