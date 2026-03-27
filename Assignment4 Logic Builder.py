# Function for FizzBuzz
def fizz_buzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)

# Counters
fizz_count = 0
buzz_count = 0
fizzbuzz_count = 0

# Loop from 1 to 50
for i in range(1, 51):
    result = fizz_buzz(i)
    print(result)

    # Count occurrences
    if result == "Fizz":
        fizz_count += 1
    elif result == "Buzz":
        buzz_count += 1
    elif result == "FizzBuzz":
        fizzbuzz_count += 1

# Print counts
print("\nCounts:")
print("Fizz:", fizz_count)
print("Buzz:", buzz_count)
print("FizzBuzz:", fizzbuzz_count)