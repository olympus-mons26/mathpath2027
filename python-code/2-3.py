# Problem 2, Part (c)

from collections import deque

def is_power_of_3(n):
    if n < 1:
        return False

    while n % 3 == 0:
        n //= 3

    return n == 1


def find_path(start, max_states=500_000):
    """
    Breadth-first search for a sequence reaching 5.

    Returns:
        path if found
        None if search limit is reached
    """

    queue = deque([(start, [start])])
    visited = {start}

    while queue and len(visited) <= max_states:
        number, path = queue.popleft()

        if number == 5:
            return path

        # Rule 1: Divisible by 3
        if number % 3 == 0:
            next_numbers = [number // 3]

        # Rule 2: Not divisible by 3
        else:
            next_numbers = [
                number * 2 + 1,
                number * 2 - 1
            ]

        for nxt in next_numbers:
            if nxt > 0 and nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, path + [nxt]))

    return None


def test_number(n):
    print("\n" + "=" * 50)
    print(f"Testing starting number: {n}")
    print("=" * 50)

    power = is_power_of_3(n)

    print(f"Is a power of 3? {'YES' if power else 'NO'}")

    path = find_path(n)

    if path:
        print("\nA valid path to 5 was found!")
        print(" -> ".join(map(str, path)))
        print(f"Number of operations: {len(path) - 1}")

        if power:
            print("\nCONJECTURE CONTRADICTION!")
            print("A power of 3 reached 5.")
        else:
            print("\nConjecture agrees with this result.")

    elif power:
        print("\nNo path found.")
        print("This agrees with the power-of-3 exclusion.")

    else:
        print("\nNo path found within the search limit.")
        print("RESULT: INCONCLUSIVE.")
        print("This does NOT prove that the number cannot reach 5.")

    return path


if __name__ == "__main__":
    print("NUMBER TRANSFORMATION CONJECTURE TESTER")
    print("Conjecture: Only powers of 3 cannot reach 5.")

    while True:
        try:
            n = int(input("\nEnter a positive starting number: "))

            if n < 1:
                print("Please enter a positive integer.")
                continue

            test_number(n)
            break

        except ValueError:
            print("Please enter a valid integer.")
