# Problem 1, Part (c)

from concurrent.futures import ProcessPoolExecutor
from multiprocessing import cpu_count, freeze_support

N = 8

MISSING = {(0, 0), (0, 7), (7, 0), (7, 7)}

VALID = {
    (r, c)
    for r in range(N)
    for c in range(N)
    if (r, c) not in MISSING
}

# A vertical crack is identified by its column boundary:
# (r, c) and (r, c+1) cross vertical crack c.
#
# A horizontal crack is identified by its row boundary:
# (r, c) and (r+1, c) cross horizontal crack r.

def crack_id(a, b):
    r1, c1 = a
    r2, c2 = b

    if r1 == r2:
        return c1  # Vertical crack: 0 through 6

    return 7 + r1  # Horizontal crack: 7 through 13


PLACEMENTS = {}

for cell in VALID:
    r, c = cell
    options = []

    for neighbour in [(r, c + 1), (r + 1, c)]:
        if neighbour in VALID:
            options.append((cell, neighbour, 1 << crack_id(cell, neighbour)))

    PLACEMENTS[cell] = options


def generate_tasks(occupied, cracks, arrangement, depth, tasks):
    if depth == 0:
        tasks.append((occupied, cracks, arrangement))
        return

    remaining = VALID - occupied

    if not remaining:
        tasks.append((occupied, cracks, arrangement))
        return

    cell = min(remaining)

    for a, b, crack in PLACEMENTS[cell]:
        if b in occupied:
            continue

        generate_tasks(
            occupied | {a, b},
            cracks | crack,
            arrangement + ((a, b),),
            depth - 1,
            tasks
        )


def solve_task(task):
    occupied, cracks, arrangement = task
    count = 0
    example = None

    def search(occupied, cracks, arrangement):
        nonlocal count, example

        remaining = VALID - occupied

        if not remaining:
            if cracks == (1 << 14) - 1:
                count += 1
                if example is None:
                    example = arrangement
            return

        cell = min(remaining)

        for a, b, crack in PLACEMENTS[cell]:
            if b in occupied:
                continue

            search(
                occupied | {a, b},
                cracks | crack,
                arrangement + ((a, b),)
            )

    search(occupied, cracks, arrangement)
    return count, example


def display_board(arrangement):
    board = [
        ["##" if (r, c) not in VALID else "  " for c in range(N)]
        for r in range(N)
    ]

    symbols = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

    for i, (a, b) in enumerate(arrangement):
        symbol = symbols[i]
        board[a[0]][a[1]] = symbol
        board[b[0]][b[1]] = symbol

    print("\nExample valid arrangement:")
    for row in board:
        print(" ".join(row))


def main():
    tasks = []

    generate_tasks(
        set(), 0, (), 8, tasks
    )

    workers = cpu_count()

    print("Domino Tiling Solver")
    print(f"CPU cores: {workers}")
    print(f"Tasks: {len(tasks)}")
    print("Searching...\n")

    total = 0
    example = None

    with ProcessPoolExecutor(max_workers=workers) as executor:
        for result, arrangement in executor.map(solve_task, tasks):
            total += result

            if example is None and arrangement is not None:
                example = arrangement

    print(f"\nTotal valid arrangements: {total}")

    if example:
        display_board(example)


if __name__ == "__main__":
    freeze_support()
    main()
