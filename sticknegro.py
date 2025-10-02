import pygame
import sys
import os

# Initialize pygame
pygame.init()

# Screen setup
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Stickman Demo")

# Clock for framerate
clock = pygame.time.Clock()


#Load frames from folder to create an animation
def load_animation(path):
    frames = []
    for filename in os.listdir(path):
        if filename.endswith("png"):
            img = pygame.image.load(os.path.join(path, filename)).convert_alpha()
            frames.append(img)
    return frames

#Load animatio from folders
idle_anim = load_animation("sprites/Idle")
walk_anim = load_animation("sprites/Walk")
run_anim = load_animation("sprites/run")
jump_anim = load_animation("sprites/Jump")

# Character position and animation state
x, y = 200, 300
frame_index = 0
frame_timer = 0
current_anim = idle_anim
animation_speed = 8  # frames per animation frame
velocity_y = 0
gravity = 1
on_ground = True
moving = False

def draw_animated_sprite(surface, x, y, animation, frame_index):
    """Draw the current animation frame at (x, y)."""
    if animation and len(animation) > 0:
        current_frame = animation[frame_index % len(animation)]
        # Center the sprite on the x, y position
        sprite_rect = current_frame.get_rect(center=(x, y))
        surface.blit(current_frame, sprite_rect)

# Game loop
while True:
    screen.fill((255, 255, 255))  # light blue background
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Key input and animation state
    keys = pygame.key.get_pressed()
    moving = False
    
    if keys[pygame.K_LEFT]:
        x -= 5
        moving = True
    if keys[pygame.K_RIGHT]:
        x += 5
        moving = True
    if keys[pygame.K_SPACE] and on_ground:
        velocity_y = -15
        on_ground = False

    # Gravity + Jump physics
    y += velocity_y
    velocity_y += gravity
    if y >= HEIGHT - 100:
        y = HEIGHT - 100
        velocity_y = 0
        on_ground = True

    # Animation logic
    if not on_ground:
        current_anim = jump_anim
    elif moving:
        current_anim = walk_anim
    else:
        current_anim = idle_anim
    
    # Update animation frame
    frame_timer += 1
    if frame_timer >= animation_speed:
        frame_timer = 0
        frame_index = (frame_index + 1) % len(current_anim) if current_anim else 0

    # Draw animated sprite
    draw_animated_sprite(screen, x, y, current_anim, frame_index)

    # Update screen
    pygame.display.flip()
    clock.tick(60)  # 60 FPS
