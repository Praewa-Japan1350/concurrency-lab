from concurrent.futures import ProcessPoolExecutor
import time
import math

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True

def count_primes(start, end):
    count = 0
    for number in range(start, end):
        if is_prime(number):
            count += 1
    return count

def run_sequential():
    start = time.time()
    total = count_primes(1, 100000)
    end = time.time()
    print("Sequential primes:", total)
    print("Sequential time:", end - start)

def run_process_pool():
    start = time.time()

    with ProcessPoolExecutor() as executor:
        results = executor.map(count_primes,
                               [1, 50000],
                               [50000, 100000])

    total = sum(results)
    end = time.time()

    print("ProcessPool primes:", total)
    print("ProcessPool time:", end - start)

if __name__ == "__main__":
    print("=== Sequential ===")
    run_sequential()

    print("\n=== Process Pool ===")
    run_process_pool()