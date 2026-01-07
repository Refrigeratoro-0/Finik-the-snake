import random 

print("""Добро пожаловать в игру "Змейка Финик" """)
random_possition_of_apple = 0
score = 0
board = {
    1: "☐", 2: "☐", 3: "☐", 4: "☐",
    5: "☐", 6: "☐", 7: "☐", 8: "☐",
    9: "☐", 10: "☐", 11: "☐", 12: "☐",
    13: "☐", 14: "☐", 15: "☐", 16: "☐",
    17: "☐", 18: "☐", 19: "☐", 20: "☐",
}

def print_game_board(board):
    print("очки:", score)
    for row in range(1, 21, 4):  
        print(f"{board[row]} {board[row+1]} {board[row+2]} {board[row+3]}")
    print()

def Create_new_apple(board):
    global random_possition_of_apple
    random_possition_of_apple = random.randint(1, 20)
    while board[random_possition_of_apple] != "☐":
        random_possition_of_apple = random.randint(1, 20)
    board[random_possition_of_apple] = "🔴"  

def find_position_by_value(board, to_cho_ischu):
    for key, value in board.items():
        if value == to_cho_ischu:
            return key
    return None  

def If_else_situation(board):
    if situation == "d" and nomer % 4 != 0:
        move = nomer + 1
    elif situation == "s" and nomer <= 16:
        move = nomer + 4
    elif situation == "a" and nomer % 4 != 1:
        move = nomer - 1
    elif situation == "w" and nomer > 4:
        move = nomer - 4
    else:
        return

    board[move] = "🐍"
    board[nomer] = "☐"

def if_xy_apple_equals_xy_snake(board, random_possition_of_apple, situation):
    global score

    if random_possition_of_apple < nomer:
        test = nomer - random_possition_of_apple

        if test == 1 and situation == "a":
            score += 1
            board[nomer] = "☐"
            board[random_possition_of_apple] = "🐍"
            Create_new_apple(board)
            return

        elif test == 4 and situation == "w":
            score += 1
            board[nomer] = "☐"
            board[random_possition_of_apple] = "🐍"
            Create_new_apple(board)
            return

        else:
            If_else_situation(board)

    elif random_possition_of_apple > nomer:
        test = random_possition_of_apple - nomer

        if test == 1 and situation == "d":
            score += 1
            board[nomer] = "☐"
            board[random_possition_of_apple] = "🐍"
            Create_new_apple(board)
            return

        elif test == 4 and situation == "s":
            score += 1
            board[nomer] = "☐"
            board[random_possition_of_apple] = "🐍"
            Create_new_apple(board)
            return

        else:
            If_else_situation(board)

board[11] = "🐍" 
Create_new_apple(board)
print_game_board(board)

while True:
    nomer = find_position_by_value(board, "🐍")  
    game_move = input("a,w,s,d? (q что бы выйти) ")

    if game_move == "q":
        print("Результат====\n Очки: \n", score, "\n-----Игра завершена")
        break 

    if game_move in ["a", "w", "s", "d"]:
        situation = game_move
        if_xy_apple_equals_xy_snake(board, random_possition_of_apple, situation)

    print_game_board(board)