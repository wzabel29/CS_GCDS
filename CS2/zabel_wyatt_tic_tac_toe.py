"""
┌───────────────────────────────────────────────────────────────────────────┐
│                               Tic Tac Toe                                 |
├───────────────────────────────────────────────────────────────────────────┤
│ Name: Wyatt Zabel                                                         │
| Course: CS2                                                               |
│ Log: Finished project (1.0)                                               |
| Bugs: N/K                                                                 │
│ Description:  Play Tic Tac Toe against another player or robot.           |
|Board is created by nested lists in list and winner is checked by cycling  |
|through list.                                                              |
└───────────────────────────────────────────────────────────────────────────┘
"""
import random

def print_board(board):
    """
    prints tic tac toe board
                    
    Args:
        board (list): list that makes up spots on tic tac toe board              
    """
    print(f"""
        {" |  ".join(board[0])}
        --+----+--
        {" |  ".join(board[1])}
        --+----+--
        {" |  ".join(board[2])}""")


def get_integer(row_or_column):
    """
    gets integer for column and row
                        
    Args:
        row_or_column(str): inputed string of row or column 
    Returns:
        num(int): row or column number -1 to fit in index format                   
        """
    while True:
        try:
            num = int(input(f"Enter {row_or_column}: "))
            
            if num not in [1, 2, 3]:
                print("Choose a number 1 to 3")
                continue
            return num - 1
        except ValueError:
            print("Enter a number from 1-3")


def get_player_move(board, x_or_o):
    """
    gets row and column
                            
    Args:
        board(list): list that makes up spots on tic tac toe board
        x_or_o(str): "X" or "O" when playing game   
    Returns:
        board adding "X" or "O"                   
    """
    print_board(board)
    print(f"Player {x_or_o}, time to pick a spot!")

    while True:
        col = get_integer("column")
        row = get_integer("row")
    
        if board[row][col] != " ":                                              #only take space if its blank
            print("That space is taken. Choose another!")
            continue
        board[row][col] = x_or_o                                                #substitute in list in list
        return board
        

def winner(board):
    """
    decides if there is a winner and who
                                
    Args:
        board(list): list that makes up spots on tic tac toe board   
    Returns:
        Tuple(boolean, str/none): if there is winner or not and who won or no one             
    """
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] != " ":        # if 3 diagonal and not space
        return True, board[0][0]
    elif board[0][2] == board[1][1] == board[2][0] and board[0][2] != " ":      #if other way across
        return True, board[0][2]

    for i in range(3):
        if board[i][0] == board [i][1] == board[i][2] and board[i][0] != " ":   #cycle through index in columns
            return True, board[i][0]
        elif board[0][i] == board [1][i] == board[2][i] and board[0][i] != " ": #cycle through inex in rows
            return True, board[0][i]
    return False, None        


def two_player(board):
    """
    Plays 2 person tic tac toe
                                
    Args:
        board(list): list that makes up spots on tic tac toe board                  
    """
    turns = 0

    while turns < 10:
        board = get_player_move(board, "X")
        win, player = winner(board)

        if win:                                                                 #if true
            print(f"Congrats player {player}") 
            return
        turns += 1
        
        if turns == 9:
            break

        board = get_player_move(board, "O")
        win, player = winner(board)

        if win: 
            print(f"Congrats player {player}") 
            return
        turns += 1
    print("Game over! It's a tie.")                                             #if never returns true


def robot_player(board):
    """
    Plays tic tac toe against a robot
                                
    Args:
        board(list): list that makes up spots on tic tac toe board                 
    """
    turns = 0
    
    while turns < 10:
        board = get_player_move(board, "X")
        win, player = winner(board)

        if win:                                                                 #if true
            print(f"Congrats player {player}") 
            return
        turns += 1
        
        if turns == 9:
            break

        while True:
            row = random.randint(0, 2)
            col = random.randint(0, 2)
        
            if board[row][col] != " ":
                continue
            board[row][col] = "O"
            break
        win, player = winner(board)
        if win: 
            print(f"Congrats player {player}") 
            return
        turns += 1
    print("Game over! It's a tie.") 


def main():
    """
    menu for what user would like to do
    """
    while True:                                                                 #while true loop
        play = input("""would you like to play:
        1) 2 player tic tac toe
        2) tic tac toe against a robot
        3) quit
        response:  """).strip()                                                 #option to play. Stripped spaces
        
        if play == "1":                                                         #if user choose option 1
            board = [[" "," "," "], [" "," "," "], [" "," "," "]]               #set to blank before playing
            two_player(board)                                                   #run against other player
        elif play == "2":                                                       #if user choose option 2
            board = [[" "," "," "], [" "," "," "], [" "," "," "]]               #set to blank before playing
            robot_player(board)                                                 #run against robot
        elif play == "3":                                                       #if user choose option 3
            break                                                               #end loop and therefore function
        else:                                                                   #if did not choose option
            print('Invalid')                                                    #display

main()