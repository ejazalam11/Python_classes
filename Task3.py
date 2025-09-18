# Function to check if a number is prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):  # check till sqrt(n)
        if n % i == 0:
            return False
    return True


# Generate list of prime numbers between 1 and 200 using list comprehension
prime_numbers = [num for num in range(1, 201) if is_prime(num)]

# Find the sum of prime numbers
sum_primes = sum(prime_numbers)

# Display results
print("Prime numbers between 1 and 200:")
print(prime_numbers)
print("\nTotal Prime Numbers:", len(prime_numbers))
print("Sum of Prime Numbers:", sum_primes)
