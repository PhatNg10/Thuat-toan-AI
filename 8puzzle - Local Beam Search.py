import heapq
import random

class Node:
    def __init__(self, pre_node, state, gen, f):
        self.pre_node = pre_node
        self.state = state
        self.gen = gen
        self.f = f
        
    def __eq__(self, other):
        return self.state == other.state
    
    def getPre_node(self):
        return self.pre_node
    
    def getState(self):
        return self.state
    
    def getGen(self):
        return self.gen
    
    def getF(self):
        return self.f
    
class Move:
    @staticmethod
    
    def moveUp(state, blank_pos):
        x = blank_pos[1]
        y = blank_pos[0]
        return swap(state, x, y, x, y - 1)
    
    def moveDown(state, blank_pos):
        x = blank_pos[1]
        y = blank_pos[0]
        return swap(state, x, y, x, y + 1)
    
    def moveLeft(state, blank_pos):
        x = blank_pos[1]
        y = blank_pos[0]
        return swap(state, x, y, x - 1, y)
    
    def moveRight(state, blank_pos):
        x = blank_pos[1]
        y = blank_pos[0]
        return swap(state, x, y, x + 1, y)
    
def toTuple(state):
    return tuple(tuple(row) for row in state)

def toList(state):
    return [list(row) for row in state]
    
def swap(state, x1, y1, x2, y2):
    new_state = [row[:] for row in state]
    new_state = toList(new_state)
    
    save = new_state[y1][x1]
    new_state[y1][x1] = new_state[y2][x2]
    new_state[y2][x2] = save

    return new_state

def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return [i, j]

def match_goal(state):
    state = toTuple(state)
    
    if state == goal:
        print("Da giai thanh cong !")
        return True

def match_rule(state):
    childs = []
    
    blank_pos = find_blank(state)
    x = blank_pos[1]
    y = blank_pos[0]
    
    if y - 1 >= 0:
        childs.append(Move.moveUp(state, blank_pos))
        
    if y + 1 < 3:
        childs.append(Move.moveDown(state, blank_pos))
        
    if x - 1 >= 0:
        childs.append(Move.moveLeft(state, blank_pos))
        
    if x + 1 < 3:
        childs.append(Move.moveRight(state, blank_pos))
        
    return childs

def print_state(node):
    state = node.getState()
    gen = node.getGen()
    for i in range(3):
        for j in range(3):
            print(state[i][j], end=" ")
        print()
    print("Gen: ", gen)
    print("---------------------------------")

def trace_path(node):
    path = []
    
    while node:
        path.append(node)
        node = node.getPre_node()
        
    path.reverse()
    return path

goal = (
    (1, 2, 3),
    (8, 0, 4),
    (7, 6, 5)
)

percept = (
    (2, 8, 3),
    (6, 0, 4),
    (1, 7, 5)
)

""" percept = (
    (1, 2, 3),
    (4, 0, 6),
    (7, 5, 8)
) """

def LBS(start_node):
    if match_goal(start_node.getState()):
        return start_node
        
    current_node = []
    current_node.append(start_node)
        
    while True:
        next_node = []
        
        for node in current_node:
            current_state = node.getState()
            if match_goal(current_state):
                return node
            
            childs = match_rule(current_state)
            
            for new_state in childs:
                new_state = toTuple(new_state)
                new_node = Node(node, new_state, node.getGen()+1, manhattan(new_state))
                next_node.append(new_node)
                
        next_node.sort(key=lambda node: node.getF())
        current_node = next_node[:3]

def manhattan(state):
    mDistance = 0
    
    for num in range(1,9):
        
        for row in range(3):
            for col in range(3):
                if state[row][col] == num:
                    
                    for r in range(3):
                        for c in range(3):
                            if goal[r][c] == num:
                                
                                mDistance += abs(r-row) + abs(c - col)
    return mDistance

# Main
print("Ban dau:")
root = Node(None, percept, 0, 0)
print_state(root)
input("Enter de tiep tuc ...")
solution = LBS(root)


print("Dap an:")
for node in trace_path(solution):
    state = node.getState()
    for i in range(3):
        for j in range(3):
            print(state[i][j], end=" ")
        print()
    print("|\nV")
print("Resolve Complete!")