# Domino Tiling Solver

A Python program that searches for valid domino tilings of an 8×8 board with its four corner squares removed.

The solver uses parallel processing to explore possible arrangements and count those that satisfy the specified crack-crossing condition.

## The Problem

The board consists of 60 squares (an 8×8 grid with its four corner squares removed).

Each domino covers exactly two adjacent squares.

The objective is to:

- Cover all 60 available squares.
- Use exactly 30 dominoes.
- Ensure every internal crack is crossed by at least one domino.

There are 14 internal cracks:

- 7 vertical cracks.
- 7 horizontal cracks.

## Features

- Exhaustive search for valid arrangements.
- Parallel processing using Python's multiprocessing support.
- Automatic use of available CPU cores.
- Counts valid arrangements.
- Displays one example arrangement.
- Avoids duplicate counting caused by different domino-placement orders.

## Requirements

- Python 3.8 or later.
- No third-party Python packages required.

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/domino-tiling-solver.git
```

Enter the project directory:

```bash
cd domino-tiling-solver
```

## Running the Program

Run the following command:

```bash
python3 domino_solver.py
```

The program automatically detects the available CPU cores and distributes independent search tasks among them.

## Output

The program displays:

- Number of CPU cores available.
- Number of independent search tasks generated.
- Total number of valid arrangements found.
- One example of a valid arrangement.

The search is exhaustive, so the final count represents all arrangements satisfying the implemented conditions, rather than an estimate.

## Counting Convention

An arrangement is defined by the positions of its dominoes.

Different orders of placing the same dominoes do not count as different arrangements.

However, rotations and reflections are counted separately when they produce different placements on the fixed board.

## Mathematical Background

For any internal crack, the number of dominoes crossing it must be even.

Since every crack must be crossed at least once, each crack must be crossed at least twice.

There are 14 cracks, so at least 28 crossings are required.

Since there are 30 dominoes and each domino crosses exactly one internal crack, there are exactly 30 crossings in total.

Consequently, every valid arrangement must have:

- Thirteen cracks crossed twice.
- One crack crossed four times.

This provides a useful mathematical condition for checking the results.

## Project Structure

```text
domino-tiling-solver/
│
├── domino_solver.py
├── README.md
├── image-question-1-3.png
└── LICENSE
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
