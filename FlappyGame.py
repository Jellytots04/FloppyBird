# Example file showing a circle moving on screen
import pygame

# pygame setup
WINDOW_WIDTH = 560
WINDOW_HEIGHT = 960
pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
running = True
dt = 0
gravityGrow = 0.2
playerGravity = 0

gravity = 3.2

player_pos = pygame.Vector2(screen.get_width() / 2, screen.get_height() / 2)

display_surface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

class player:
    def __init__(self, gravity, jumpPower, pos, points):
        self.gravity = gravity
        self.jumpPower = jumpPower
        self.pos = pos
        self.points = points

    def jump(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_SPACE]:
            print("Hi I have been pressed, in the class")
            playerGravity = 0
            player_pos.y -= 5000 * dt

    def addPoint(points):
        return points + 1

class playerOne(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("FloppyBird/assets/Bird.png")

        self.rect = self.image.get_rect()

        self.rect.bottomleft = (x,y)

        def update(self):
            pass

player_Group = pygame.sprite.Group()

player(playerGravity, 5000*dt, player_pos, 0)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Updates our sprites
    player_Group.update()
    player_Group.draw(display_surface)

    # Temp formula for gravity lmao
    playerGravity += gravityGrow+(playerGravity*0.01)

    player_pos.y += playerGravity

    # fill the screen with a color to wipe away anything from last frame
    screen.fill("light blue")

    pygame.draw.circle(screen, "red", player_pos, 40)

    keys = pygame.key.get_pressed()

    pygame.key.set_repeat()

    if keys[pygame.K_SPACE]:
        print("Hi I have been pressed")
        playerGravity = 0
        player_pos.y -= 5000 * dt
#       pygame.K_SPACE = False

    if keys[pygame.K_SPACE]:
        print("Printed release")
        pass
    # for ev in pygame.event.get():
    #     print("For 1")
    #     if ev.type == pygame.KEYUP:
    #         print("If 1")
    #         if ev.key == pygame.K_SPACE:
    #             playerGravity = 0
    #             player_pos.y -= 5000 * dt
    #             print("This worked")

    # flip() the display to put your work on screen
    pygame.display.flip()

    print(playerGravity)
    # limits FPS to 60
    # dt is delta time in seconds since last frame, used for framerate-
    # independent physics.
    dt = clock.tick(60) / 1000

pygame.quit()