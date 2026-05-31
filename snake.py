import pygame
import random

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

cell_size = 20
grid_width = 40
grid_height = 30

x, y = grid_width // 2, grid_height // 2
snake_body = [(x, y), (x - 1, y), (x - 2, y)]

direction = "RIGHT"

apple_x = random.randint(0, grid_width - 1)
apple_y = random.randint(0, grid_height - 1)

running = True
score = 0  # Initial score

while running:
    screen.fill("gray")

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_LEFT, pygame.K_a) and direction != "RIGHT":
                direction = "LEFT"
            elif event.key in (pygame.K_RIGHT, pygame.K_d) and direction != "LEFT":
                direction = "RIGHT"
            elif event.key in (pygame.K_UP, pygame.K_w) and direction != "DOWN":
                direction = "UP"
            elif event.key in (pygame.K_DOWN, pygame.K_s) and direction != "UP":
                direction = "DOWN"

    head_x, head_y = snake_body[0]

    # Per-tick observation: distance to each border (for the RL agent)
    border_dist_left = grid_height - head_x
    border_dist_right = grid_width - head_x
    border_dist_up = grid_height - head_y
    border_dist_down = grid_width - head_y

    state = {
        "Up": border_dist_up,
        "Down": border_dist_down,
        "Left": border_dist_left,
        "Right": border_dist_right,
    }

    if direction == "LEFT":
        head_x -= 1
    elif direction == "RIGHT":
        head_x += 1
    elif direction == "UP":
        head_y -= 1
    elif direction == "DOWN":
        head_y += 1

    new_head = (head_x, head_y)
    if new_head in snake_body[1:]:
        running = False

    if head_x < 0 or head_x >= grid_width or head_y < 0 or head_y >= grid_height:
        running = False

    if new_head == (apple_x, apple_y):
        snake_body.insert(0, new_head)
        score += 1
        apple_x = random.randint(0, grid_width - 1)
        apple_y = random.randint(0, grid_height - 1)
    else:
        snake_body.insert(0, new_head)
        snake_body.pop()

    for segment in snake_body:
        pygame.draw.rect(
            screen,
            "green",
            pygame.Rect(
                segment[0] * cell_size,
                segment[1] * cell_size,
                cell_size,
                cell_size,
            ),
        )

    pygame.draw.rect(
        screen,
        "red",
        pygame.Rect(
            apple_x * cell_size,
            apple_y * cell_size,
            cell_size,
            cell_size,
        ),
    )

    pygame.display.flip()
    clock.tick(6)

pygame.quit()
