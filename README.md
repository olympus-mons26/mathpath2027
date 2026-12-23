# MathPath 2027

This repository contains Python experiments and supporting images for selected problems from the **MathPath 2027 Qualifying Test (QT)**.

MathPath is a residential summer mathematics program for students interested in exploring challenging mathematics in a collaborative environment. Learn more at [mathpath.org](https://mathpath.org) or visit the [2027 qualifying test information](https://www.mathpath.org/apply/qualifyingtest).

## Repository contents

| Path | Description |
| --- | --- |
| [`python-code/1-3.py`](python-code/1-3.py) | Searches the 8 x 8 board with the four corner squares removed for domino arrangements that cross every horizontal and vertical crack. |
| [`python-code/2-3.py`](python-code/2-3.py) | Interactive breadth-first-search tool for the number-transforming puzzle in Problem 2, Part (c). |
| [`python-code/6-3.py`](python-code/6-3.py) | Generates and saves colorful circular diagrams for captivating segment constructions in Problem 6, Part (c). |
| [`images-questions/`](images-questions/) | Board and diagram images associated with the qualifying-test problems. |

## Running the scripts

Python 3 is required.

The first script uses only the Python standard library and can be run with:

```bash
python3 python-code/1-3.py
```

The Problem 2 script is interactive:

```bash
python3 python-code/2-3.py
```

Enter a positive starting integer when prompted. The program prints a path to 5 when one is found.

The Problem 6 script uses Matplotlib. Install it if needed:

```bash
python3 -m pip install matplotlib
python3 python-code/6-3.py
```

It prompts for `n >= 3` and saves a diagram as `captivating_n<n>.png` in the directory from which it is run.

## About the qualifying test

The qualifying test asks students to investigate several mathematical problems and explain their reasoning clearly. Solutions should include full explanations and partial work. The test also imposes strict rules about independent work, external resources, AI use, calculators, and submission formatting.

The official [qualifying-test page](https://www.mathpath.org/apply/qualifyingtest) is the source for current rules, deadlines, and application information.

## Author

This project was coded by [Baljit Panda](https://github.com/olympus-mons26).

## License

See [`LICENSE`](LICENSE) for licensing information.