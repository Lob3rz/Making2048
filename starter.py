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

def move_up(current_board):
    new_board = initialize_board() #start with blank slate for updated board

    for column in range(4): # iterate through each column, yes, seems backwards. 
        destination_row = 0 #Ends up being last row with an empty tile
        for row in range(4): #iterate through each row now
            value = current_board[row][column] #take the value, pos 1, then pos 5, then pos 9...
            if value != 0: #If the value is not zero, then we need to move to the next row. 
                new_board[destination_row][column] = value #Since it was non-zero, we need to keep it. move it to where it just was!
                destination_row += 1

    return new_board

def move_down(current_board):
    new_board = initialize_board() #start with blank slate for updated board

    for column in range(4): # iterate through each column, yes, seems backwards. 
        destination_row = 3 #Ends up being last row with an empty tile
        for row in range(3,-1,-1): #iterate through each row now
            value = current_board[row][column] #take the value, pos 1, then pos 5, then pos 9...
            if value != 0: #If the value is not zero, then we need to move to the next row. 
                new_board[destination_row][column] = value #Since it was non-zero, we need to keep it. move it to where it just was!
                destination_row -= 1

    return new_board

def move_left(current_board):

    new_board = initialize_board() #start with blank slate for updated board
    for row in range(4): #NOW iterate through each ROW
        destination_column = 0 #Ends up being last column with an empty tile
        for column in range(4): #Iterate through the columns
            value = current_board[row][column] #take the value, pos 1, then pos 2, then pos 3...
            if value != 0: #If the value is not zero, then we need to move to the next column. 
                new_board[row][destination_column] = value #Since it was non-zero, we need to keep it. move it to where it just was!
                destination_column += 1
    return new_board

def move_right(current_board):

    new_board = initialize_board() #start with blank slate for updated board
    for row in range(4): #NOW iterate through each ROW
        destination_column = 3 #Ends up being last column with an empty tile
        for column in range(3,-1,-1): #Iterate through the columns
            value = current_board[row][column] #take the value, pos 1, then pos 2, then pos 3...
            if value != 0: #If the value is not zero, then we need to move to the next column. 
                new_board[row][destination_column] = value #Since it was non-zero, we need to keep it. move it to where it just was!
                destination_column -= 1
    return new_board

def main():
    board = initialize_board()
    show_board(board)
    board[0] = [4,0,2,8]
    for i in range(3):
        board = update_board(board)
        show_board(board)

        board = move_up(board)
        show_board(board)
        board = move_down(board)
        show_board(board)
        board = move_left(board)
        show_board(board)
        board = move_right(board)
        show_board(board)


if __name__ == "__main__":
    main()
    