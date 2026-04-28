import random



class GeneticOptimizer:
    def __init__(self, names, distances):
        self.names = names
        self.distances = distances

    def _route_length(self, route):
        total = 0
        for i in range(len(route) - 1):
            total += self.distances[route[i]][route[i+1]]
        return total

    def _crossover(self, p1, p2):
        size = len(p1)
        start, end = sorted(random.sample(range(size), 2))
        child = [None] * size
        child[start:end] = p1[start:end]
        ptr = 0
        for gene in p2:
            if gene not in child:
                while child[ptr] is not None: ptr += 1
                child[ptr] = gene
        return child

    def run(self, pop_size=4000, generations=10000, mutation_rate=0.6, elitism=False):
        """
        Optymalizuje trasę algorytmem genetycznym.
        :param pop_size: liczba osobników w populacji
        :param generations: liczba pokoleń
        :param mutation_rate: prawdopodobieństwo mutacji
        :param elitism: czy najlepszy osobnik przechodzi do kolejnego pokolenia
        """
        population = [random.sample(self.names, len(self.names)) for _ in range(pop_size)]
        tournament_size = 5
        for _ in range(generations):
            population.sort(key=self._route_length)
            new_population = []

            if elitism:
                new_population.append(population[0])

            while len(new_population) < pop_size:
                t1 = random.sample(population, tournament_size)
                t2 = random.sample(population, tournament_size)
                p1 = min(t1, key=self._route_length)
                p2 = min(t2, key=self._route_length)
                child = self._crossover(p1, p2)
                if random.random() < mutation_rate:
                    idx1, idx2 = random.sample(range(len(child)), 2)
                    child[idx1], child[idx2] = child[idx2], child[idx1]
                new_population.append(child)
            population = new_population[:pop_size]
        best_route = min(population, key=self._route_length)
        self.best_length = self._route_length(best_route)
        return best_route

    def route_score_percent(self, route):
        """
        Zwraca ocenę trasy w procentach względem najlepszego znalezionego rozwiązania.
        100% = najlepsza znana trasa, mniej = gorsza.
        """
        if not hasattr(self, 'best_length') or self.best_length == 0:
            return 0.0
        length = self._route_length(route)
        return (self.best_length / length) * 100 if length > 0 else 0.0

    def astar(self, start, goal, heuristic):
        """
        Szkielet funkcji A* (A-star) do znalezienia najkrótszej ścieżki w grafie.
        start: wierzchołek początkowy
        goal: wierzchołek końcowy
        heuristic: funkcja heurystyczna h(n)
        """
        import heapq
        open_set = []
        heapq.heappush(open_set, (0, start))
        came_from = {}
        g_score = {node: float('inf') for node in self.names}
        g_score[start] = 0
        f_score = {node: float('inf') for node in self.names}
        f_score[start] = heuristic(start, goal)

        while open_set:
            _, current = heapq.heappop(open_set)
            if current == goal:
                # Odtwórz ścieżkę
                path = [current]
                while current in came_from:
                    current = came_from[current]
                    path.append(current)
                return path[::-1]
            for neighbor in self.distances[current]:
                tentative_g = g_score[current] + self.distances[current][neighbor]
                if tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score[neighbor] = tentative_g + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score[neighbor], neighbor))
        return None