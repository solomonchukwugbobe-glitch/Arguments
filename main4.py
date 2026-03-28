import random

def create_food():
    return random.randint(1, 10)

def move_snake(position, move):
    if move == "w":
        return position + 1
    elif move == "s":
        return position - 1
    elif move == "d":
        return position + 2
    elif move == "a":
        return position - 2
    else:
        return position
    
def play():
    snake = 5
    score = 0
    food = create_food()

    print("🐍 Snake Game Started!")
    print("Use w(up) S(down) A(left) D(right)")

    while True:
        print("\nSnake at:", snake, "|Food at:", food)
        move = input("Move: ").lower()
        snake = move_snake(snake, move)

        if snake < 1 or snake > 10:
            print("💀 Hit the wall! Game Over!")
            break

        if snake == food:
            score += 1
            print("🍎 You ate food! Score:", score)
            food = create_food()

    print("Final Score:", score)

play()