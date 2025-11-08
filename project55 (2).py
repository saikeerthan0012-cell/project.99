# The game board is a list of 10 strings. Index 0 is ignored, 
# and indices 1-9 represent the actual board positions.
board = [' '] * 10 

def draw_board(board):
    """Prints the current state of the Tic-Tac-Toe board."""
    # Board layout: 7 | 8 | 9 (Top Row) to 1 | 2 | 3 (Bottom Row)
    print('\n')
    print(' ' + board[7] + ' | ' + board[8] + ' | ' + board[9])
    print('---|---|---')
    print(' ' + board[4] + ' | ' + board[5] + ' | ' + board[6])
    print('---|---|---')
    print(' ' + board[1] + ' | ' + board[2] + ' | ' + board[3])
    print('\n')

def is_space_free(board, position):
    """Checks if a cell on the board is currently empty."""
    return board[position] == ' '

def is_winner(bo, le):
    """Checks for all 8 possible winning combinations for a given player symbol (le)."""
    return ((bo[7] == le and bo[8] == le and bo[9] == le) or # Top Row
    (bo[4] == le and bo[5] == le and bo[6] == le) or # Middle Row
    (bo[1] == le and bo[2] == le and bo[3] == le) or # Bottom Row
    (bo[7] == le and bo[4] == le and bo[1] == le) or # Left Column
    (bo[8] == le and bo[5] == le and bo[2] == le) or # Middle Column
    (bo[9] == le and bo[6] == le and bo[3] == le) or # Right Column
    (bo[7] == le and bo[5] == le and bo[3] == le) or # Diagonal (\)
    (bo[9] == le and bo[5] == le and bo[1] == le)) # Diagonal (/)

def get_player_move(player_symbol):
    """Prompts the current player for a move and ensures the input is valid."""
    while True:
        try:
            # Player inputs a position from 1 to 9
            move = int(input(f"Player {player_symbol}, enter your move (1-9): "))
            if 1 <= move <= 9:
                return move
            else:
                print("Invalid input. Please enter a number between 1 and 9.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def is_board_full(board):
    """Checks if the board is completely filled (used to determine a draw)."""
    for i in range(1, 10):
        if is_space_free(board, i):
            return False
    return True

def play_game():
    """The main function to run the Tic-Tac-Toe game."""
    global board
    board = [' '] * 10 # Reset the board for a new game
    
    player1 = 'X'
    player2 = 'O'
    current_player = player1
    game_running = True

    # --- CUSTOM WELCOME MESSAGE ---
    print("----------------------------")
    print("👋 **Welcome to MVM games** 👋")
    print("----------------------------")
    print("Player 1 is 'X', Player 2 is 'O'.")
    print("Use numbers 1-9 to choose a position (like a phone keypad).")

    while game_running:
        draw_board(board)
        
        # 1. Get a valid move
        while True:
            move = get_player_move(current_player)
            if is_space_free(board, move):
                break
            else:
                print("That position is already taken. Choose another.")

        # 2. Place the symbol
        board[move] = current_player
        
        # 3. Check for a win
        if is_winner(board, current_player):
            draw_board(board)
            print(f"🎉 **Player {current_player} wins the game!** 🎉")
            game_running = False
        
        # 4. Check for a draw
        elif is_board_full(board):
            draw_board(board)
            print("It's a **Draw!** 🤝")
            game_running = False
        
        # 5. Switch turns
        else:
            current_player = player2 if current_player == player1 else player1

# Loop to allow players to play multiple times
while True:
    play_game()
    response = input("Do you want to play again? (y/n): ").lower()
    if response != 'y':
        print("\nThank you for playing at MVM games! Goodbye.")
        break
