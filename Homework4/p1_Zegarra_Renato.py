from typing import Iterator


# Part a - Iterator Class
class RndSeq:
    """Generate a sequence of pseudo-random numbers."""

    def __init__(self, x0: int, n: int) -> None:
        """Initialize the seed and number of values."""
        self.x = x0
        self.n = n
        self.count = 0

    def __iter__(self) -> "RndSeq":
        """Return the iterator object."""
        return self

    def __next__(self) -> int:
        """Return the next pseudo-random number."""

        # Stop when n numbers have been generated
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration

        # Calculate the next number using the LCG formula
        self.x = (22695477 * self.x + 1) % (2 ** 32)

        self.count += 1
        return self.x


# Part b - Generator
def rnd_gen(x0: int, n: int) -> Iterator[int]:
    """Generate n pseudo-random numbers."""

    x = x0
    count = 0

    # Continue indefinitely if n is negative
    while n < 0 or count < n:
        x = (22695477 * x + 1) % (2 ** 32)
        count += 1
        yield x


def main() -> None:
    """Demonstrate the iterator class and generator."""

    # Part a - Generate 10 numbers with seed 2
    print("Part a - Iterator Class:")
    rnd = RndSeq(2, 10)
    print(list(rnd))

    # Part b - Generate 10 numbers with seed 2
    print("\nPart b - Generator:")
    print(list(rnd_gen(2, 10)))


if __name__ == "__main__":
    main()