import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, ListedColormap

HERE = Path(__file__).resolve().parent
INK = "#182f46"
MUTED = "#496079"
SCALE = LinearSegmentedColormap.from_list(
    "scores",
    [(0, "#f7fbfd"), (0.50, "#c8ebe5"), (0.75, "#6dc9c2"),
     (0.90, "#177f89"), (1, "#11365f")],
)


def read_csv(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as file:
        return list(csv.reader(file))


def grid(ax, rows, columns):
    ax.set_xticks([x - .5 for x in range(1, columns)], minor=True)
    ax.set_yticks([y - .5 for y in range(1, rows)], minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="both", length=0, pad=8, labelcolor=INK, labelsize=12)
    ax.xaxis.tick_top()
    for spine in ax.spines.values():
        spine.set_visible(False)


def metrics():
    header, *rows = read_csv("metrics.csv")
    values = [[float(v) for v in row[1:]] for row in rows]
    fig, ax = plt.subplots(figsize=(11, 4.65))
    fig.subplots_adjust(left=.345, right=.98, top=.88, bottom=.16)
    image = ax.imshow(values, aspect="auto", cmap=SCALE, vmin=0, vmax=1)
    ax.set_xticks(range(len(header) - 1), header[1:], weight="bold")
    ax.set_yticks(range(len(rows)), [row[0] for row in rows])
    grid(ax, len(rows), len(header) - 1)
    for y, row in enumerate(values):
        for x, value in enumerate(row):
            ax.text(x, y, f"{value:.2f}", ha="center", va="center", fontsize=13,
                    color="white" if value >= .88 else INK, weight="medium")
    scale = fig.add_axes([.345, .072, .635, .023])
    bar = fig.colorbar(image, cax=scale, orientation="horizontal", ticks=[0, .25, .5, .75, 1])
    bar.outline.set_visible(False)
    bar.ax.tick_params(length=0, colors=MUTED, labelsize=10)
    fig.savefig(HERE / "metrics.png", dpi=180, facecolor="white", bbox_inches="tight", pad_inches=.18)
    plt.close(fig)


def confusion_matrices():
    header, *rows = read_csv("counts.csv")
    assert header[1:] == ["TN", "FP", "FN", "TP"]
    fig, axes = plt.subplots(1, len(rows), figsize=(12, 3.15))
    fig.subplots_adjust(left=.092, right=.98, top=.66, bottom=.23, wspace=.52)
    colors = ListedColormap(["#d5efec", "#ffe4c9"])
    for ax, (name, *counts) in zip(axes, rows):
        tn, fp, fn, tp = map(int, counts)
        total = tn + fp + fn + tp
        ax.imshow([[0, 1], [1, 0]], cmap=colors, aspect="auto")
        ax.set_title(name, fontsize=12, weight="bold", color=INK, pad=16)
        ax.set_xticks([0, 1], ["Pred. 0", "Pred. 1"])
        ax.set_yticks([0, 1], ["True 0", "True 1"])
        grid(ax, 2, 2)
        for index, value in enumerate([tn, fp, fn, tp]):
            y, x = divmod(index, 2)
            ax.text(x, y, f"{value:,}", ha="center", va="center", weight="bold",
                    fontsize=17, color="#055756" if x == y else "#934001")
        ax.set_xlabel(f"{fp + fn} errors in {total:,} cases", labelpad=11,
                      fontsize=12, color=MUTED)
    fig.savefig(HERE / "confusion-matrices.png", dpi=180, facecolor="white",
                bbox_inches="tight", pad_inches=.2)
    plt.close(fig)


if __name__ == "__main__":
    metrics()
    confusion_matrices()
