# init
board = ["1","2","3","4","5","6","7","8","9"]

def print_board(board):
    print(f"{board[0]} | {board[1]} | {board[2]}")
    print("---------")
    print(f"{board[3]} | {board[4]} | {board[5]}")
    print("---------")
    print(f"{board[6]} | {board[7]} | {board[8]}")

def get_player_choice():
    while True:
        try:
            choice = int(input("Enter a number (1-9) to place your mark: "))
            if 1 <= choice <= 9:
                return choice
            else:
                print("Invalid input. Please enter a number between 1 and 9.")
        except ValueError:
            print("Invalid input. Please enter a number between 1 and 9.")

def update_board(board, choice, player):
    # Adjust choice to be a 0-indexed list position
    index = choice - 1
    # Check if the square is already taken
    if board[index] in ["X", "O"]:
        return False  # Return False to indicate an invalid move
    else:
        board[index] = player
        return True   # Return True to indicate a valid move
    
def check_win(board, player):
    # Check for rows
    if (board[0] == board[1] == board[2] == player) or \
       (board[3] == board[4] == board[5] == player) or \
       (board[6] == board[7] == board[8] == player):
        return True
    # Check for columns
    if (board[0] == board[3] == board[6] == player) or \
       (board[1] == board[4] == board[7] == player) or \
       (board[2] == board[5] == board[8] == player):
        return True
    # Check for diagonals
    if (board[0] == board[4] == board[8] == player) or \
       (board[2] == board[4] == board[6] == player):
        return True
    return False

def check_draw(board):
    for square in board:
        if square not in ["X", "O"]:
            return False
    return True

# Initialize a game state
current_player = "X"
game_over = False
board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

while not game_over:
    # 1. Print the board
    print_board(board)
    # 2. Get the player's choice
    choice = get_player_choice()
    # 3. Update the board (and check if the move was valid)
    if update_board(board, choice, current_player):
        # 4. Check for a win
        if check_win(board, current_player):
            print_board(board)
            print(f"Player {current_player} wins!")
            game_over = True
        # 5. Check for a draw
        elif check_draw(board):
            print_board(board)
            print("The game is a draw!")
            game_over = True
        # 6. Switch players
        else:
            current_player = "O" if current_player == "X" else "X"
    else:
        print("That spot is already taken! Try again.")