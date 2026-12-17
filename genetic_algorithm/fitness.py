from settings import TARGET


# Score an individual by counting characters that match the target position.
def calculate_fitness(individual):
    fitness_score = 0

    for i in range(len(TARGET)):
        if individual[i] == TARGET[i]:
            fitness_score += 1

    return fitness_score

