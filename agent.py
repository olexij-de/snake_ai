# agent.py
import random

ACTIONS = ["STRAIGHT", "LEFT", "RIGHT"]

def get_scores(state):
    """Поки random. Пізніше сюди піде нейронка — вона отримує state."""
    print(state)  # ← тут друкуємо state, який прийшов з snake.py
    return [random.random(), random.random(), random.random()]

def action(scores):
    return ACTIONS[scores.index(max(scores))]