def prime_generator():
    number = 2
    while True:
        is_prime = True
        for i in range(2, number):
            if number % i == 0:
                is_prime = False
                break
        if is_prime:
            yield number
        number += 1

primes = prime_generator()
for _ in range(20):
    print(next(primes))