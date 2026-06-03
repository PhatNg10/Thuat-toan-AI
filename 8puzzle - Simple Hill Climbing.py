import heapq

class Node:
    def __init__(self, pre_node, state, gen, heuristic):
        self.pre_node = pre_node
        self.state = state
        self.gen = gen
        self.heuristic = heuristic
        
    def __eq__(self, other):
        return self.state == other.state
    
    def getPre_node(self):
        return self.pre_node
    
    def getState(self):
        return self.state
    
    def getGen(self):
        return self.gen
    
    def getHeuristic(self):
        return self.heuristic
    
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
    (4, 5, 6),
    (7, 8, 0)
)

percept = (
    (2, 8, 3),
    (1, 5, 6),
    (4, 7, 0)
)

""" percept = (
    (1, 2, 3),
    (4, 0, 6),
    (7, 5, 8)
) """

# Thuật toán Greedy (heuristic tính sô ô sai vị trí)
def Greedy(start_node):
    if start_node.getState() == goal:
        return start_node
    
    frontier = []  # Frontier chứa node
    explored = set()    # Explored chứa state tuple
    counter = 0
    
    heapq.heappush(frontier, (start_node.getHeuristic(), counter, start_node))
    
    while(True):
        
        _, _, current_node = heapq.heappop(frontier)
        current_state = current_node.getState()
        
        print_state(current_node)
        
        explored.add(current_state)
        
        for child in match_rule(current_state):
            child = toTuple(child)
            
            if child not in explored and not any(node.getState() == child for _, _, node in frontier):
                new_node = Node(current_node, toTuple(child), current_node.getGen()+1, calcHe(child))
                
                if calcHe(child) == 0:
                    return new_node
                
                heapq.heappush(frontier, (new_node.getHeuristic(), counter, new_node))
                counter += 1

def calcHe(state):
    state = toTuple(state)
    
    heuristic = 0
    
    for row in range(3):
        for col in range(3):
            if state[row][col] != goal[row][col] and state[row][col] != 0:
                heuristic += 1
    
    return heuristic

# Main
print("Ban dau:")
root = Node(None, percept, 0, 0)
print_state(root)
input("Enter de tiep tuc ...")
solution = Greedy(root)
print("Dap an:")
for node in trace_path(solution):
    state = node.getState()
    for i in range(3):
        for j in range(3):
            print(state[i][j], end=" ")
        print()
    print("|\nV")
print("Resolve Complete!")