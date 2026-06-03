from collections import deque

class Node:
    def __init__(self, pre_node, state, gen):
        self.pre_node = pre_node
        self.state = state
        self.gen = gen
        
    def __eq__(self, other):
        return self.state == other.state
    
    def getPre_node(self):
        return self.pre_node
    
    def getState(self):
        return self.state
    
    def getGen(self):
        return self.gen
    
class Move:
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

# Return a Node or Failue or Cutoff
def DLS(root, depth):
    print("======================")
    print(f" DEPTH={depth}")
    print("======================")
    
    if match_goal(root.getState()):
        return True, root
    
    frontier = deque()
    explored = set()
    frontier.append(root)
    
    result = False, None
    
    while frontier:
        current_node = frontier.pop()
        current_state = current_node.getState()
        
        explored.add(current_state)
        
        print_state(current_node)
        
        if current_node.getGen() == depth:
            result = True, None
            continue
        
        else:
            for child in match_rule(current_state):
                child = toTuple(child)
                
                if child not in explored and not any(node.getState() == child for node in frontier):
                    new_node = Node(current_node, child, current_node.getGen() + 1)
                    
                    if match_goal(child):
                        return True, new_node
                    
                    frontier.append(new_node)
                
    return result

def IDS(root):
    depth = 0
    while True:
        found, node = DLS(root, depth)
        if found == False:
            print("Khong the giai duoc !")
            return None
        else:
            if node is not None:
                return node
        depth += 1

# Main
print("Ban dau:")
root = Node(None, percept, 0)
print_state(root)
input("Enter de tiep tuc ...")
solution = IDS(root)
print("Dap an:")
for node in trace_path(solution):
    state = node.getState()
    for i in range(3):
        for j in range(3):
            print(state[i][j], end=" ")
        print()
    print("|\nV")
print("Resolve Complete!")