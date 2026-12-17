import random
from settings import ALPHABET


# Randomly replace characters according to the supplied mutation rate.
def mutate(individual, mutation_rate):
    mutated_individual = ""

    for character in individual:
        if random.random() < mutation_rate:
            character = random.choice(ALPHABET)

        mutated_individual += character

    return mutated_individual