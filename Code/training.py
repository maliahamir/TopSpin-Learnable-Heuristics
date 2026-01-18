import random

from topspin import TopSpinState


def generate_training_data(n, k, iteration, num_states=1000):
    depth = min((iteration + 1) * 5, 100)
    random_states = []
    for _ in range(num_states):
        s = TopSpinState(list(range(1, n+1)), k)
        for _ in range(random.randint(1, depth)):
            random_number = random.randint(1, 3)
            if random_number == 1:
                s = s.move_left()
            if random_number == 2:
                s = s.move_right()
            if random_number == 3:
                s = s.flip()
        random_states.append(s)
    return random_states


def bellmanUpdateTraining(bellman_update_heuristic):
    for j in range(10000):
        print(f"iteration: {j}")
        costs = []
        states = generate_training_data(bellman_update_heuristic._n, bellman_update_heuristic._k, int(j/100))
        for s in states:
            if s.is_goal():
                costs.append(0)
                continue
            s_neighbors = s.get_neighbors()
            if any([s.is_goal for s in s_neighbors]):
                costs.append(1)
                continue
            s_neighbors_predictions = bellman_update_heuristic.get_h_values(s_neighbors)
            s_cost = 1 + min(s_neighbors_predictions)
            costs.append(s_cost)
        bellman_update_heuristic.train_model(input_data=states, output_labels=costs)
        if j % 100 == 0:
            bellman_update_heuristic.save_model()
