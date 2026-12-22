board = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

        
def show_board():
    
    print("┌───┬───┬───┐")    #Unicode Box Drawing Characters eta copy past kora 
    print("| "+board[0][0]+" | "+board[0][1]+" | "+board[0][2]+" | ")  # my logic- print kore kore then ashanurup box enechi
    print("├───┼───┼───┤") #copy past kora
    print("| "+board[1][0]+" | "+board[1][1]+" | "+board[1][2]+" | ")  # my logic 
    print("├───┼───┼───┤") #copy past kora
    print("| " +board[2][0]+" | "+board[2][1]+" | "+board[2][2]+" | ")  # my logic 
    print("└───┴───┴───┘") #copy past kora
    
    
    
    
    
    # for row in board:
    #     print("|".join(row))
    #     print("-"*5)
        
def check_winner():
    #check rows
    for row in board:
        if row[0] == row[1] == row[2] != " ":
            return row[0]
            
    #check columns
    for column in range(3):
        if board[0][column] == board[1][column] == board[2][column] != " ":
            return board[0][column]
        
    #check diagonals
    if board[0][0] == board[1][1] == board[2][2] != " ":
        return board[0][0]
    
    if board[0][2] == board[1][1] == board[2][0] != " ":
        return board[0][2]
    
    return None
        

player_1 = input("Enter Player 1 Name: ").upper()
player_2 = input("Enter Player 2 Name: ").upper()

player_1_symbol = input(f"{player_1},choose your symbol (x or o): ").upper()

while player_1_symbol not in ["X","O"]:
    print("Invalid Symbol! Choose X or O")
    player_1_symbol = input("Choose symbol again: ").upper()

if player_1_symbol == "X":
    player_2_symbol = "O"

else:
    player_2_symbol = "X"
    
player = player_1_symbol

for turn in range(9):        # ekhan theke puro tuk loop e rakhbo coz turn ashbe eke r por ek ar winner check krbe,,(main game logic start here)
    show_board()           # board update hbe ti ei function call krchi
    
    if player == player_1_symbol:
        print(f"{player_1}'s turn ({player_1_symbol})")
        
    else:
        print(f"{player_2}'s turn ({player_2_symbol})")
        
    row = int(input("Enter Row (1-3): ")) -1
    column = int(input("Enter Column (1-3): ")) -1
    
    #position detect korte hbe jate input 0-2 er bahire na beroy jay ..
    
    if row not in range(3) or column not in range(3):
        print("Invalid Position! Please Try Again.")
        continue
        
    if board[row][column] != " ":
        print("This is already filled up! Try again.")
        continue
    
    board[row][column] = player
    
    winner = check_winner()
    
    if winner:
        show_board()
        
        if winner == player_1_symbol:
            print(f"Congratulations {player_1} ! You Win :)")
            
        else:
            print(f"Congratulations {player_2} ! You Win :)")
            
        break
        
    
    # player switch korbo ekhon,,,
    
    if player == player_1_symbol:
        player = player_2_symbol
        
    else:
        player = player_1_symbol
        

else:      # eta for loop er else ,,orthat range(9) prjnto loop ses hole eta execute hbe ,,
    
    show_board()
    print("Game Draw !")

            
            
        


