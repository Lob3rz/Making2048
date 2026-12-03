import random


#Positions are 1 through 16, yes, confusing, looping like reading
def main():
    #print('Hello 2048')
    pass

def initialize_board(): #Making the starting board
    board = [[0,0,0,0],
             [0,0,0,0],
             [0,0,0,0],
             [0,0,0,0]]
    return board
def show_board(currentboard):
    
    for row in currentboard: #Iterates through the rows (outermost lists)
        for column in row: #Iterates through the columns (inner lists)
            print(str(column), end="  ")   #end prevents newline and adds whatever is in quotes
        print() #Added this to print a newline
    print()
    return

def find_empty(current_board): #use divmod(row,4) gives a value (x,y) and can be rows/columns

    position = 0
    empty_positions = []
    for row in current_board:
        for value in row: 
            if value == 0:
                empty_positions.append(position)
            position += 1
    return empty_positions

def spawn_tile(current_board):
    empty_positions = find_empty(current_board)
    if not empty_positions: #if list is empty ie. we are full of numbers
        return None
    position = random.choice(empty_positions)
    value = random.choices([2, 4], weights=[0.9, 0.1])[0] #Selects a 2 or 4 with weights. use [0] to make it an int, choices returns a list

    return position,value

def update_board(current_board):
    tile = spawn_tile(current_board)

    if tile is None:
        print('you probably lost bro, board might b full')
        return current_board
    
    position, value = tile
    row, column = divmod(position, 4)
    current_board[row][column] = value
    return current_board

def main():
    board = initialize_board()
    show_board(board)
    for i in range(16):
        update_board(board)
        show_board(board)
    update_board(board)
    show_board(board)


if __name__ == "__main__":
    main()
    