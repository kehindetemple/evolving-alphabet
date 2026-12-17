from settings import TARGET, POPULATION_SIZE
from genetic_algorithm.population import generate_population
from genetic_algorithm.fitness import calculate_fitness
from genetic_algorithm.selection import tournament_selection
from genetic_algorithm.crossover import crossover
from genetic_algorithm.mutation import mutate

# Initialize the population and evolutionary state.
population = generate_population()
MUTATION_RATE = 0.01
generation = 0

# Run generations until the target string is found.
while True:
    generation += 1

    # Evaluate the current population and report the best candidate.
    best_individual = max(population, key=calculate_fitness)
    best_fitness = calculate_fitness(best_individual)
    print(f"Generation: {generation} | Best: {best_individual} | Fitness: {best_fitness}")

    # End the evolution when the target has been found.
    if best_individual == TARGET:
        print("Target found!")
        break

    # Build the next generation by selecting parents, crossing over,
    # and mutating each offspring.
    new_population = []

    for i in range(POPULATION_SIZE):
        parent1 = tournament_selection(population)
        parent2 = tournament_selection(population)
        offspring = crossover(parent1, parent2)
        offspring = mutate(offspring, MUTATION_RATE)
        new_population.append(offspring)

    population = new_population