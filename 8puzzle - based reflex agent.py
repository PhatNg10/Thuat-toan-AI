import random
import copy

current_state = []

# Chuyển matrix thành tuple
def toTuple(matrix):
    return tuple(tuple(row) for row in matrix)

# Tạo 8 puzzle ngẫu nhiên
numbers = random.sample(range(0, 9), 9)
indexNum = 0
for i in range(3):
    row = []
    for j in range(3):
        row.append(numbers[indexNum])
        indexNum += 1
    current_state.append(row)
""" 
current_state = [
    [1, 2, 3],
    [4, 0, 6],
    [7, 5, 8]
] """

# Trạng thái mục tiêu
goal = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 0]
]

# Các hàm di chuyển
def moveUp(x, y, matrix):
    new_matrix = copy.deepcopy(matrix)
    new_matrix[y][x], new_matrix[y-1][x] = new_matrix[y-1][x], new_matrix[y][x]
    return new_matrix

def moveDown(x, y, matrix):
    new_matrix = copy.deepcopy(matrix)
    new_matrix[y][x], new_matrix[y+1][x] = new_matrix[y+1][x], new_matrix[y][x]
    return new_matrix

def moveLeft(x, y, matrix):
    new_matrix = copy.deepcopy(matrix)
    new_matrix[y][x], new_matrix[y][x-1] = new_matrix[y][x-1], new_matrix[y][x]
    return new_matrix

def moveRight(x, y, matrix):
    new_matrix = copy.deepcopy(matrix)
    new_matrix[y][x], new_matrix[y][x+1] = new_matrix[y][x+1], new_matrix[y][x]
    return new_matrix

# List lưu các trạng thái đã đi qua
visited = set()

# Đếm bước
count = -1

# Kiểm tra rules
def resolve(matrix):
    print("------------------------------")
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            print(matrix[i][j], end = " ")
        print()
    
    if matrix == goal:
            print("Da giai xong")
            return True
    
    global count
    count += 1
    print("Lan di chuyen thu:", count)
    
    # Lưu trạng thái
    visited.add(toTuple(matrix))
    
    # Tìm vị trí trống
    position = None
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if (matrix[i][j] == 0):
                position = [i, j]
                break
        if (position != None):
                break
            
    y = position[0]
    x = position[1]
    
    # Xét các khả năng
    if (y != 0):
        potential_state = moveUp(x, y, matrix)
        if toTuple(potential_state) not in visited:
            if resolve(potential_state):
                return True

    if (y != 2):
        potential_state = moveDown(x, y, matrix)
        if toTuple(potential_state) not in visited:
            if resolve(potential_state):
                return True
    
    if (x != 0):
        potential_state = moveLeft(x, y, matrix)
        if toTuple(potential_state) not in visited:
            if resolve(potential_state):
                return True
        
    if (x != 2):
        potential_state = moveRight(x, y, matrix)
        if toTuple(potential_state) not in visited:
            if resolve(potential_state):
                return True
            
    return False
# Main
print("Ban dau:")
for i in range(len(current_state)):
    for j in range(len(current_state[i])):
        print(current_state[i][j], end = " ")
    print()

con = input("Enter de tiep tuc")

if resolve(current_state):
    print("Tim thay loi giai")
else:
    print("Khong tim thay loi giai")