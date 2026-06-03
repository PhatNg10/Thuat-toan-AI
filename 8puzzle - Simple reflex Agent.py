import random

matrix = []

numbers = random.sample(range(0, 9), 9)

indexNum = 0
for i in range(3):
    row = []
    for j in range(3):
        row.append(numbers[indexNum])
        indexNum += 1
    matrix.append(row)

def moveUp(x, y):
    global matrix
    save = matrix[y][x]
    matrix[y][x] = matrix[y-1][x]
    matrix[y-1][x] = save

def moveDown(x, y):
    global matrix
    save = matrix[y][x]
    matrix[y][x] = matrix[y+1][x]
    matrix[y+1][x] = save

def moveLeft(x, y):
    global matrix
    save = matrix[y][x]
    matrix[y][x] = matrix[y][x-1]
    matrix[y][x-1] = save

def moveRight(x, y):
    global matrix
    save = matrix[y][x]
    matrix[y][x] = matrix[y][x+1]
    matrix[y][x+1] = save

def rule_match(state, inputButton):
    y = state[0]
    x = state[1]
    
    if (x == 0 and y == 0):
        if (inputButton == "d"):
            moveRight(x, y)
        elif (inputButton == "s"):
            moveDown(x, y)
    
    if (x == 1 and y == 0):
        if (inputButton == "a"):
            moveLeft(x, y)
        elif (inputButton == "d"):
            moveRight(x, y)
        elif (inputButton == "s"):
            moveDown(x, y)
    
    if (x == 2 and y == 0):
        if (inputButton == "a"):
            moveLeft(x, y)
        elif (inputButton == "s"):
            moveDown(x, y)
        
    if (x == 0 and y == 1):
        if (inputButton == "w"):
            moveUp(x, y)
        elif (inputButton == "d"):
            moveRight(x, y)
        elif (inputButton == "s"):
            moveDown(x, y)
    
    if (x == 1 and y == 1):
        if (inputButton == "a"):
            moveLeft(x, y)
        elif (inputButton == "w"):
            moveUp(x, y)
        elif (inputButton == "d"):
            moveRight(x, y)
        elif (inputButton == "s"):
            moveDown(x, y)
            
    if (x == 2 and y == 1):
        if (inputButton == "a"):
            moveLeft(x, y)
        elif (inputButton == "w"):
            moveUp(x, y)
        elif (inputButton == "s"):
            moveDown(x, y)
    
    
    if (x == 0 and y == 2):
        if (inputButton == "w"):
            moveUp(x, y)
        elif (inputButton == "d"):
            moveRight(x, y)
    
    if (x == 1 and y == 2):
        if (inputButton == "a"):
            moveLeft(x, y)
        elif (inputButton == "w"):
            moveUp(x, y)
        elif (inputButton == "d"):
            moveRight(x, y)
    
    if (x == 2 and y == 2):
        if (inputButton == "a"):
            moveLeft(x, y)
        elif (inputButton == "w"):
            moveUp(x, y)
        
print("Ban dau:")
for i in range(len(matrix)):
    for j in range(len(matrix[i])):
        print(matrix[i][j], end = " ")
    print()

count = 0
while(True):
    state = None

    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if (matrix[i][j] == 0):
                state = [i, j]
                break
            if (state != None):
                break
                
    print("Vi tri cua 0 la [y, x]: ", state)
    print("Nhap q de thoat")
    print("Nhap inputButton (ASWD): ")
    inputButton = input()
    if inputButton == "q":
        break
        
    rule_match(state, inputButton)

    print("Trang thai hien tai: ")
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            print(matrix[i][j], end = " ")
        print()