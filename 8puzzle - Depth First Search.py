from collections import deque

class Node:
    def __init__(self, pre_node, state, genaration):
        self.pre_node = pre_node
        self.state = state
        self.genaration = genaration
        
    def __eq__(self, other):
        return self.state == other.state
        
    def getPre_node(self):
        return self.pre_node
    
    def getState(self):
        return self.state
    
    def getGenaration(self):
        return self.genaration

class Move:
    def move_up(state, pos_blank):
        x = pos_blank[1]
        y = pos_blank[0]
        return swap(state, x, y, x, y - 1)
    
    def move_down(state, pos_blank):
        x = pos_blank[1]
        y = pos_blank[0]
        return swap(state, x, y, x, y + 1)
    
    def move_left(state, pos_blank):
        x = pos_blank[1]
        y = pos_blank[0]
        return swap(state, x, y, x - 1, y)
    
    def move_right(state, pos_blank):
        x = pos_blank[1]
        y = pos_blank[0]
        return swap(state, x, y, x + 1, y)

def toTuple(state):
    return tuple(tuple(row) for row in state)

def toList(state):
    return [list(row) for row in state]

# Swap trả về state mới
def swap(state, x1, y1, x2, y2):
    new_state = [row[:] for row in state]
    
    save = new_state[y1][x1]
    new_state[y1][x1] = new_state[y2][x2]
    new_state[y2][x2] = save
    
    return new_state

# find_blank() trả về [y, x]
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return [i, j]

# math_goal() trả về True
def match_goal(state):
    state = toTuple(state)
    if state == goal:
        print_state(state)
        print("Da Giai Thanh Cong!")
        return True

# match_rule() trả về List các child state
def match_rule(state, pos_blank):
    state = toList(state)
    
    x = pos_blank[1]
    y = pos_blank[0]
    
    child = list()
    
    if (y - 1 >= 0):
        child.append(Move.move_up(state, pos_blank))
        
    if (y + 1 < 3):
        child.append(Move.move_down(state, pos_blank))
        
    if (x - 1 >= 0):
        child.append(Move.move_left(state, pos_blank))
        
    if (x + 1 < 3):
        child.append(Move.move_right(state, pos_blank))
        
        
    return child

# trace_path() trả về List các node đường đi từ gen 1-> 2-> 3-> n...
def trace_path(solution):
    path = []
    current_node = solution
    
    while current_node:
        path.append(current_node)
        current_node = current_node.getPre_node()
        
    path.reverse()
    return path

def print_state(state):
    state = toList(state)
    for i in range(3):
        for j in range(3):
            print(state[i][j], end=" ")
        print()
    print("------------------------------")

percept = [
    [1, 2, 3],
    [4, 5, 6],
    [0, 7, 8]
]

percept = toTuple(percept)

""" percept = (
    (8, 6, 7),
    (2, 5, 4),
    (3, 0, 1)
) """

goal = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 0)
)

def DFS(start_Node):
    
    explored = set()
    frontier = deque()
    
    if (match_goal(start_Node.getState())):
        return start_Node
    
    frontier.append(start_Node)
    
    while frontier:
        
        current_Node = frontier.pop()
        current_state = current_Node.getState()
        
        print_state(current_state)
        
        explored.add(current_state)
        
        pos_blank = find_blank(current_state)
        
        child = match_rule(current_state, pos_blank)
        
        for state in child:
            state = toTuple(state)
            
            if (match_goal(state)):
                new_Node = Node(current_Node, state, current_Node.getGenaration() + 1)
                return new_Node
            
            if (state not in explored and not any(node.getState() == state for node in frontier)):
                new_Node = Node(current_Node, state, current_Node.getGenaration() + 1)
                frontier.append(new_Node)

# Main
root = Node(None, percept, 0)

print("Bat dau:")
print_state(root.getState())

input("Enter de tiep tuc...")

solution = DFS(root)

for node in trace_path(solution):
    print_state(node.getState())