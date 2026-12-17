import random
from genetic_algorithm.fitness import calculate_fitness


# Select five candidates at random and return the fittest tournament member.
def tournament_selection(population):
    tournament = random.sample(population, 5)

    winner = max(tournament, key=calculate_fitness)

    return winner