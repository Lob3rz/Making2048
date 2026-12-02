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
    return

def spawn_tile():
    position = random.randint(0,15) #Selects a random position on the board
    print(position)
    value = random.choices([2, 4], weights=[0.9, 0.1])[0] #Selects a 2 or 4 with weights. use [0] to make it an int, choices returns a list
    print(value)#Now a bare intiger
    return position,value

def is_zero(current_board): #use divmod(row,4) gives a value (x,y) and can be rows/columns
    for i in t:
        return
    zeros_list = 0
    return zeros_list

def replace_tile(position,value,current_board):

    updated_board = []
    return updated_board

__init__ = main() #Idk what this is for tbh
    

currentboard = initialize_board()
# print(currentboard)
show_board(currentboard)
#Testing here to see if day1 branch worked
spawn_tile()