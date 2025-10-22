def is_prime(n):
    """
    Checks if a given integer n is a prime number.
    A prime number is a natural number greater than 1 
    that has no positive divisors other than 1 and itself.
    """
    # 0 and 1 are not prime numbers
    if n < 2:
        return False
    
    # 2 is the only even prime number
    if n == 2:
        return True
    
    # All other even numbers are not prime
    if n % 2 == 0:
        return False
    
    # Check for factors from 3 up to the square root of n, 
    # only checking odd numbers
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
        
    return True

# Example Usage:
print(f"Is 17 prime? {is_prime(17)}") # Output: Is 17 prime? True
print(f"Is 15 prime? {is_prime(15)}") # Output: Is 15 prime? False
print(f"Is 2 prime? {is_prime(2)}")   # Output: Is 2 prime? True
print(f"Is 1 prime? {is_prime(1)}")   # Output: Is 1 prime? False
