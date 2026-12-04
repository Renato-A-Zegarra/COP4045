from itertools import islice, filterfalse
from functools import reduce
from typing import Iterator
from p1_Zegarra_Renato import rnd_gen


# Part a
def gen_rndtup(m: int) -> Iterator[tuple[int, int]]:
    """Generate an infinite sequence of random tuples."""

    gen = rnd_gen(1, -1)

    while True:
        # Generate two random numbers between 0 and m-1
        a = next(gen) % m
        b = next(gen) % m

        # Make sure a is less than or equal to b
        if a > b:
            a, b = b, a

        yield (a, b)


def main() -> None:
    """Demonstrate functional programming operations."""

    # Part a
    print("Part a:")

    # Display the first 10 generated tuples
    print(list(islice(gen_rndtup(10), 10)))

    # Part b
    print("\nPart b:")

    # Remove tuples whose sum is less than 6
    tuples = filterfalse(
        lambda t: t[0] + t[1] < 6,
        gen_rndtup(10)
    )

    # Display the first 8 matching tuples
    print(list(islice(tuples, 8)))

    # Part c
    print("\nPart c:")

    # Generate random numbers between 0 and 100
    gen1 = (x % 101 for x in rnd_gen(1, -1))
    gen2 = (x % 101 for x in rnd_gen(2, -1))

    # Combine the generators and filter the tuples
    tuples = ((a, b) for a, b in zip(gen1, gen2)
              if a <= b)

    # Display the first 8 matching tuples
    for t in islice(tuples, 8):
        print(t)

    # Part d
    print("\nPart d:")

    # Map random numbers to the range 0 to 100
    numbers = map(lambda x: x % 101, rnd_gen(1, -1))

    # Keep numbers that are divisible by 13
    numbers = filter(lambda x: x % 13 == 0, numbers)

    # Display the first 10 matching numbers
    print(list(islice(numbers, 10)))

    # Part e
    print("\nPart e:")

    # Keep tuples whose sum is at least 5
    tuples = filter(
        lambda t: t[0] + t[1] >= 5,
        gen_rndtup(10)
    )

    # Select the first 10 matching tuples
    tuples = list(islice(tuples, 10))

    # Separate the first and second components
    a_values = map(lambda t: t[0], tuples)
    b_values = map(lambda t: t[1], tuples)

    # Calculate the sum of each component
    sum_a = reduce(lambda x, y: x + y, a_values, 0)
    sum_b = reduce(lambda x, y: x + y, b_values, 0)

    print((sum_a, sum_b))


if __name__ == "__main__":
    main()