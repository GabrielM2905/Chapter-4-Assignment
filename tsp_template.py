import random

MAX_TRIALS = 100

tsp = [[0, 400, 500, 300],
       [400, 0, 300, 500],
       [500, 300, 0, 400],
       [300, 500, 400, 0]
       ]
cities = len(tsp)

def Value(state):
    distance = 0
    for i in range(len(state)):
        distance += tsp[state[i]][state[(i+1) % cities]]
    return distance
    
def get_neighbor(state):
    neighbor = state.copy()
    i, j = random.sample(range(cities), 2)
    neighbor[i], neighbor[j] = neighbor[j], neighbor[i]
    return neighbor

def hill_climbing(state):
    for _ in range (MAX_TRIALS):
        neighbor = get_neighbor(state)
        if Value(neighbor) < Value(state):
            state = neighbor
        return state

best_state = []
best_dist = 100000
for k in range(20):
    state = list(range(cities))
    random.shuffle(state)
    state = hill_climbing(state)
    v = Value(state)
    if best_dist > v:
        best_dist = v
        best_state = state
    
print(best_state, best_dist)
