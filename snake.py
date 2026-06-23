# snake.py
import pygame
import random
from agent import action, get_scores

pygame.init()

screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

cell_size = 20
grid_width = 40
grid_height = 30

COMPASS = ["UP", "RIGHT", "DOWN", "LEFT"]
TURN_OFFSET = {"STRAIGHT": 0, "LEFT": -1, "RIGHT": 1}

# [ДОДАНО] словник для руху
DIRECTION_DELTA = {
    "UP": (0, -1),
    "RIGHT": (1, 0),
    "DOWN": (0, 1),
    "LEFT": (-1, 0),
}


def apply_turn(direction, turn):
    i = COMPASS.index(direction)
    return COMPASS[(i + TURN_OFFSET[turn]) % 4]


# [ДОДАНО]
def get_new_cell(head_x, head_y, direction):
    dx, dy = DIRECTION_DELTA[direction]
    return (head_x + dx, head_y + dy)


# [ДОДАНО]
def is_dangerous(cell, snake_body, grid_width, grid_height):
    x, y = cell
    if (x, y) in snake_body[1:]:
        return True
    if x < 0 or x >= grid_width or y < 0 or y >= grid_height:
        return True
    return False


x, y = grid_width // 2, grid_height // 2
snake_body = [(x, y), (x - 1, y), (x - 2, y)]

direction = "RIGHT"

apple_x = random.randint(0, grid_width - 1)
apple_y = random.randint(0, grid_height - 1)

score = 0
running = True

while running:
    screen.fill("gray")
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    head_x, head_y = snake_body[0]

    # [ДОДАНО] обчислюємо небезпеку до формування state
    dangers = {}
    for turn in ["STRAIGHT", "LEFT", "RIGHT"]:
        new_direction = apply_turn(direction, turn)
        cell = get_new_cell(head_x, head_y, new_direction)
        dangers[turn] = is_dangerous(cell, snake_body, grid_width, grid_height)

    # 1) Спочатку будуємо state з поточного кадру
    state_online = {
        "Up": head_y,
        "Down": grid_height - 1 - head_y,
        "Left": head_x,
        "Right": grid_width - 1 - head_x,
        "Apple_x": [apple_x, apple_y],
        "Snake_head": [head_x, head_y],
        "Snake_direction": direction,
        # [ДОДАНО] аура небезпеки
        "danger_straight": dangers["STRAIGHT"],
        "danger_left": dangers["LEFT"],
        "danger_right": dangers["RIGHT"],
    }
    # 2) Передаємо state в агента → отримуємо хід
    scores = get_scores(state_online)
    chosen_turn = action(scores)
    direction = apply_turn(direction, chosen_turn)

    # 3) Рухаємо змійку (не змінено)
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
                segment[0] * cell_size, segment[1] * cell_size, cell_size, cell_size
            ),
        )
    pygame.draw.rect(
        screen,
        "red",
        pygame.Rect(apple_x * cell_size, apple_y * cell_size, cell_size, cell_size),
    )
    pygame.display.flip()
    clock.tick(6)
pygame.quit()
