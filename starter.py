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

#__init__ = main() #Idk what this is for tbh
    

currentboard = initialize_board()
# print(currentboard)
show_board(currentboard)
#Testing here to see if day1 branch worked