# filename: find_primes.py
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

primes_below_50 = [n for n in range(50) if is_prime(n)]
print(primes_below_50)