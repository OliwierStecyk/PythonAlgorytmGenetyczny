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

    def run(self, pop_size=40, generations=100):
        population = [random.sample(self.names, len(self.names)) for _ in range(pop_size)]
        
        for _ in range(generations):
            population.sort(key=self._route_length)
            selected = population[:pop_size//2]
            new_population = list(selected)
            
            while len(new_population) < pop_size:
                p1, p2 = random.sample(selected, 2)
                child = self._crossover(p1, p2)
                if random.random() < 0.2:
                    idx1, idx2 = random.sample(range(len(child)), 2)
                    child[idx1], child[idx2] = child[idx2], child[idx1]
                new_population.append(child)
            population = new_population
        
        return min(population, key=self._route_length)