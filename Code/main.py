from heuristics import BaseHeuristic, BellmanUpdateHeuristic
from BWAS import BWAS
from topspin import TopSpinState
import time
import random
import numpy as np


def generate_random_instance(depth, n, k):
    s = TopSpinState(list(range(1, n + 1)), k)
    last_move = None
    i = 0
    while i < depth:
        random_number = random.randint(1, 3)
        if random_number == 1 and last_move != 2:
            s = s.move_left()
            last_move = random_number
            i += 1
        if random_number == 2 and last_move != 1:
            s = s.move_right()
            last_move = random_number
            i += 1
        if random_number == 3 and last_move != 3:
            s = s.flip()
            last_move = random_number
            i += 1
    return s.board


def tests(bu_heuristic):
    instance_1 = [1, 7, 10, 3, 6, 9, 5, 8, 2, 4, 11]  # easy instance
    instance_2 = [1, 5, 11, 2, 6, 3, 9, 4, 10, 7, 8]  # hard instance

    n = 11
    k = 4
    number_of_instances = 40
    wbs = [(2, 1), (2, 100), (5, 1), (5, 100)]
    initial_depth = 28

    base_runtimes = []
    base_expansions = []
    base_paths_lengths = []
    bellman_runtimes = []
    bellman_expansions = []
    bellman_paths_lengths = []

    base_runtimes_average = []
    base_expansions_averages = []
    base_paths_lengths_average = []
    bellman_runtimes_average = []
    bellman_expansions_average = []
    bellman_paths_lengths_average = []

    for wb in wbs:
        depth = initial_depth
        for i in range(number_of_instances+2):
            if i == 0:
                instance = instance_1
            elif i == 1:
                instance = instance_2
            else:
                instance = generate_random_instance(depth, n, k)
            print(f"~~~~~~~~~~~~ W={wb[0]}, B={wb[1]} ~~~~~~~~~~~")
            print(f"~~~~~~~~~~~~ instance={instance} ~~~~~~~~~~~")
            print("Base Heuristic")
            topspin_instance = TopSpinState(instance, k)
            base_heuristic = BaseHeuristic(n, k)
            start_time = time.time()
            path, expansions = BWAS(topspin_instance, wb[0], wb[1], base_heuristic.get_h_values, 1000000)
            end_time = time.time()
            base_expansions.append(expansions)
            elapsed_time = end_time - start_time
            base_runtimes.append(elapsed_time)
            print(f"Elapsed time: {elapsed_time} seconds")
            if path is not None:
                base_paths_lengths.append(len(path))
                print("expansions: "+str(expansions))
                print("path length: "+str(len(path)))
            else:
                print("unsolvable")

            print("Bellman Heuristic")
            topspin_instance = TopSpinState(instance, k)
            start_time = time.time()
            path, expansions = BWAS(topspin_instance, wb[0], wb[1], bu_heuristic.get_h_values, 1000000)
            end_time = time.time()
            bellman_expansions.append(expansions)
            elapsed_time = end_time - start_time
            bellman_runtimes.append(elapsed_time)
            print(f"Elapsed time: {elapsed_time} seconds")
            if path is not None:
                bellman_paths_lengths.append(len(path))
                print("expansions: "+str(expansions))
                print("path length: "+str(len(path)))
            else:
                print("unsolvable")

            depth += 1

        base_runtimes_average.append(np.mean(base_runtimes))
        base_expansions_averages.append(np.mean(base_expansions))
        base_paths_lengths_average.append(np.mean(base_paths_lengths))
        bellman_runtimes_average.append(np.mean(bellman_runtimes))
        bellman_expansions_average.append(np.mean(bellman_expansions))
        bellman_paths_lengths_average.append(np.mean(bellman_paths_lengths))

    print(wbs)
    print(base_runtimes_average)
    print(bellman_runtimes_average)
    print(base_expansions_averages)
    print(bellman_expansions_average)
    print(base_paths_lengths_average)
    print(bellman_paths_lengths_average)


if __name__ == "__main__":
    bellman_heuristic = BellmanUpdateHeuristic(11, 4)
    bellman_heuristic.load_model()
    tests(bellman_heuristic)
