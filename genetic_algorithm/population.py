import random
from settings import TARGET, ALPHABET, POPULATION_SIZE


# Construct one random candidate with the same length as the target.
def generate_individual():
    individual = ""

    for i in range(len(TARGET)):
        character = random.choice(ALPHABET)
        individual += character

    return individual


# Build the initial population from independently generated individuals.
def generate_population():
    population_list = []

    for i in range(POPULATION_SIZE):
        random_string = generate_individual()
        population_list.append(random_string)

    return population_list