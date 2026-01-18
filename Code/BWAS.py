from queue import PriorityQueue
from topspin import TopSpinState


class Node:
    def __init__(self, s: TopSpinState, g, p, f):
        self.s = s
        self.g = g
        self.p = p
        self.f = f

    def __lt__(self, other):
        if self.f == other.f:
            return self.g > other.g
        return self.f < other.f

    def __eq__(self, other):
        return self.f == other.f and self.g == other.g and self.s == other.s


def path_to_goal(n):
    path = []
    while n:
        path.append(n.s)
        n = n.p
    if len(path) == 0:
        return None
    return path[::-1]  # Reverse


def BWAS(start, W, B, heuristic_function, T):
    OPEN = PriorityQueue()
    CLOSED = {}
    UB = float('inf')
    n_UB = None
    LB = 0
    expansions = 0
    n_start = Node(s=start, g=0, p=None, f=heuristic_function([start])[0])
    OPEN.put(n_start)
    while not OPEN.empty() and expansions <= T:
        generated = []
        batch_expansions = 0
        while (not OPEN.empty()) and (batch_expansions < B) and (expansions <= T):
            n = OPEN.get()
            expansions += 1
            batch_expansions += 1
            if len(generated) == 0:
                LB = max(n.f, LB)
            if n.s.is_goal():
                if UB > n.g:
                    UB = n.g
                    n_UB = n
                continue
            for s_prime in n.s.get_neighbors():
                g_prime = n.g + 1
                if (s_prime not in CLOSED) or (g_prime < CLOSED[s_prime]):
                    CLOSED[s_prime] = g_prime
                    generated.append((s_prime, g_prime, n))
        if LB >= UB:
            return path_to_goal(n_UB), expansions
        if len(generated) > 0:
            generated_states = [gen[0] for gen in generated]
            heuristics = heuristic_function(generated_states)
            for i in range(len(generated)):
                s, g, p = generated[i]
                h = heuristics[i]
                n_s = Node(s, g, p, g + W*h)
                OPEN.put(n_s)
    return path_to_goal(n_UB), expansions
