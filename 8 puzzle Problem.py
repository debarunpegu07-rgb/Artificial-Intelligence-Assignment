
import heapq


initial_state = (1, 2, 3,
                 4, 0, 6,
                 7, 5, 8)

goal_state = (1, 2, 3,
              4, 5, 6,
              7, 8, 0)



def heuristic(state):
    distance = 0

    for i, value in enumerate(state):
        if value == 0:
            continue

        current_row = i // 3
        current_col = i % 3

        goal_index = value - 1
        goal_row = goal_index // 3
        goal_col = goal_index % 3

        distance += (
            abs(current_row - goal_row)
            + abs(current_col - goal_col)
        )

    return distance



def get_neighbors(state):
    neighbors = []
    zero_index = state.index(0)

    row = zero_index // 3
    col = zero_index % 3

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_index = new_row * 3 + new_col

            new_state = list(state)
            new_state[zero_index], new_state[new_index] = (
                new_state[new_index],
                new_state[zero_index]
            )

            neighbors.append(tuple(new_state))

    return neighbors



def a_star(start, goal):
    priority_queue = []
    heapq.heappush(
        priority_queue,
        (heuristic(start), 0, start)
    )

    came_from = {start: None}
    cost_so_far = {start: 0}

    while priority_queue:
        _, g, current = heapq.heappop(priority_queue)

        if g != cost_so_far[current]:
            continue

        if current == goal:
            path = []

            while current is not None:
                path.append(current)
                current = came_from[current]

            return path[::-1]

        for neighbor in get_neighbors(current):
            new_cost = g + 1

            if (neighbor not in cost_so_far or
                    new_cost < cost_so_far[neighbor]):

                cost_so_far[neighbor] = new_cost
                came_from[neighbor] = current

                f = new_cost + heuristic(neighbor)

                heapq.heappush(
                    priority_queue,
                    (f, new_cost, neighbor)
                )

    return None



def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()



print("Initial State:")
display(initial_state)

solution = a_star(initial_state, goal_state)

if solution:
    print("Solution Found!")
    print("Total moves:", len(solution) - 1)

    for step, state in enumerate(solution):
        print("Step", step)
        display(state)
else:
    print("No solution exists.")
