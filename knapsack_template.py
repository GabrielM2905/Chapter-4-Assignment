import random
from math import exp

MAX_TRIALS = 100
MAX_SIDEWAYS = 100

Objects = {'A': (10, 2), 'B': (6, 3), 'C': (4, 8),
           'D': (8, 5), 'E': (9, 5), 'F': (7, 6)}
C = 15
Items = list(Objects.keys())
nObjects = len(Objects)

def Value(state):
    # write your code here
    # Hint: you will need to use Items list to access the
    #       Objects weights and values
    total_weight = 0
    total_value = 0
    for i in range(nObjects):
        if state[i] == 1:
            total_weight += Objects[Items[i]][0]
            total_value += Objects[Items[i]][1]
    if total_weight > C:
            return -1
    return total_value
                                    

def get_neighbor(state):
    # write your code here
    neighbor = state.copy()
    i = random.randint(0, nObjects - 1)
    neighbor[i] = 1 - neighbor[i]
    return neighbor
    
def hill_climbing(state):
    # write your code here
    trials = 0
    sideways = 0

    current_state = state
    current_value = Value(state)
    best_state = current_state
    best_value = current_value
    
    while trials < MAX_TRIALS:
        neighbor = get_neighbor(current_state)
        neighbor_value = Value(neighbor)

        if neighbor_value == -1:
            trials += 1
            continue

        if neighbor_value > current_value:
            current_state = neighbor
            current_value = neighbor_value
            best_state = neighbor
            best_value = neighbor_value
            sideways = 0

        elif neighbor_value == current_value and sideways < MAX_SIDEWAYS:
            best_state = neighbor
            sideways += 1
        else:
            trials += 1

    return best_state
    
bestValue = -1
bestState = []
for k in range(40):
    state = [random.randrange(2) for k in range(nObjects)]
    random.shuffle(state)
    state = hill_climbing(state)
    v = Value(state)
    
    if bestValue < v:
        bestValue = v
        bestState = state
print('Best state found: ', bestState, bestValue)
    
