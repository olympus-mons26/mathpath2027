# Problem 6, Part (c)
import math
import matplotlib.pyplot as plt


def generate_captivating_diagram(n: int):
    if n < 3:
        raise ValueError("n must be at least 3.")

    # Assign each point i (0 to n-1) to one of 4 groups: 0, 1, 2, or 3
    groups = {i: i % 4 for i in range(n)}

    # Place n points evenly around a circle
    points = {}
    for i in range(n):
        angle = 2 * math.pi * i / n
        points[i] = (math.cos(angle), math.sin(angle))

    # Color rule for edges between two different groups:
    # (0, 1) and (2, 3) -> red
    # (1, 2) and (3, 0) -> green
    # (0, 2) and (1, 3) -> blue
    color_map = {
        frozenset({0, 1}): "red",
        frozenset({2, 3}): "red",
        frozenset({1, 2}): "green",
        frozenset({3, 0}): "green",
        frozenset({0, 2}): "blue",
        frozenset({1, 3}): "blue",
    }

    fig, ax = plt.subplots(figsize=(7, 7))
    drawn_edges = 0
    total_possible_edges = n * (n - 1) // 2

    # Draw segments only between points in different groups
    for i in range(n):
        for j in range(i + 1, n):
            gi, gj = groups[i], groups[j]
            if gi != gj:
                edge_color = color_map[frozenset({gi, gj})]
                x1, y1 = points[i]
                x2, y2 = points[j]
                ax.plot([x1, x2], [y1, y2], color=edge_color, linewidth=1.5, alpha=0.8)
                drawn_edges += 1

    # Draw the n points around the circle and label them
    for i in range(n):
        x, y = points[i]
        ax.scatter(x, y, s=120, color="black", zorder=5)
        ax.text(
            1.12 * x,
            1.12 * y,
            f"{i + 1} (G{groups[i] + 1})",
            ha="center",
            va="center",
            fontsize=10,
            fontweight="bold",
        )

    pct = (drawn_edges / total_possible_edges) * 100
    ax.set_title(
        f"Captivating Diagram for n = {n}\n"
        f"Drawn segments: {drawn_edges} / {total_possible_edges} ({pct:.1f}%)",
        fontsize=12,
        pad=15,
    )
    ax.set_xlim(-1.35, 1.35)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")
    plt.tight_layout()

    output_file = f"captivating_n{n}.png"
    plt.savefig(output_file, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved diagram to {output_file} ({drawn_edges}/{total_possible_edges} segments, {pct:.1f}%)")


if __name__ == "__main__":
    while True:
        try:
            n_input = int(input("Enter the number of points n (>= 3): "))
            if n_input < 3:
                print("Please enter an integer greater than or equal to 3.")
                continue
            generate_captivating_diagram(n_input)
            break
        except ValueError:
            print("Invalid input. Please enter a whole number.")
    