import random
import math

def exponencial(lambd):
    u = random.random()
    return -math.log(1 - u) / lambd


def normal(mu, sigma):

    u1 = random.random()
    u2 = random.random()
    z = math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)
    return mu + sigma * z


def normal_positiva(mu, sigma, min_val=0.01, max_tries=20):
    for _ in range(max_tries):
        x = normal(mu, sigma)
        if x > 0:
            return x
    return min_val