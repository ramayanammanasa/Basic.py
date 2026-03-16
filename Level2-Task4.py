def generate_fibonacci(n):
    fib_sequence = [0, 1]

    while len(fib_sequence) < n:
        next_term = fib_sequence[-1] + fib_sequence[-2]
        fib_sequence.append(next_term)

    return fib_sequence[:n]
num_terms = int(input("Enter the number of terms: "))
fibonacci_sequence = generate_fibonacci(num_terms)
print("Fibonacci sequence:", fibonacci_sequence)

