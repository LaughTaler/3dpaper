from __future__ import annotations

import math
import re
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import AutoMinorLocator, MultipleLocator


ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "publication"

SERIES = {
    "proposed_cl": {
        "file": "cl-rfile(1).out",
        "label": "Proposed mesh",
        "metric": "cl",
        "color": "#0072B2",
    },
    "proposed_cd": {
        "file": "cd-rfile(1).out",
        "label": "Proposed mesh",
        "metric": "cd",
        "color": "#0072B2",
    },
    "pointwise_cl": {
        "file": "report-def-0-rfile.out",
        "label": "Pointwise mesh",
        "metric": "cl",
        "color": "#D55E00",
    },
    "pointwise_cd": {
        "file": "report-def-1-rfile.out",
        "label": "Pointwise mesh",
        "metric": "cd",
        "color": "#D55E00",
    },
}

Y_CONFIG = {
    "cl": {
        "label": r"Lift coefficient, $C_l$",
        "limits": (0.10, 0.38),
        "major": 0.05,
        "legend": "lower right",
    },
    "cd": {
        "label": r"Drag coefficient, $C_d$",
        "limits": (0.00, 0.18),
        "major": 0.03,
        "legend": "upper right",
    },
}


def configure_style() -> None:
    mpl.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["Times New Roman", "Times", "STIXGeneral"],
            "mathtext.fontset": "stix",
            "font.size": 8.0,
            "axes.labelsize": 8.5,
            "axes.linewidth": 0.8,
            "xtick.labelsize": 7.5,
            "ytick.labelsize": 7.5,
            "xtick.direction": "in",
            "ytick.direction": "in",
            "xtick.major.size": 3.2,
            "ytick.major.size": 3.2,
            "xtick.minor.size": 1.8,
            "ytick.minor.size": 1.8,
            "xtick.major.width": 0.75,
            "ytick.major.width": 0.75,
            "xtick.minor.width": 0.55,
            "ytick.minor.width": 0.55,
            "legend.fontsize": 7.5,
            "legend.frameon": False,
            "lines.linewidth": 1.25,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": "none",
            "savefig.facecolor": "white",
            "figure.facecolor": "white",
        }
    )


def read_out(path: Path) -> tuple[np.ndarray, np.ndarray]:
    rows: list[tuple[int, float]] = []
    pattern = re.compile(r"^\s*(\d+)\s+([-+0-9.eE]+)\s*$")
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        match = pattern.match(line)
        if match:
            rows.append((int(match.group(1)), float(match.group(2))))
    if not rows:
        raise ValueError(f"No numeric iteration data found in {path}")
    data = np.asarray(rows, dtype=float)
    return data[:, 0], data[:, 1]


def style_axis(ax: mpl.axes.Axes, metric: str, x_max: float) -> None:
    cfg = Y_CONFIG[metric]
    ax.set_xlim(0, x_max)
    ax.set_ylim(*cfg["limits"])
    ax.set_xlabel("Iteration")
    ax.set_ylabel(cfg["label"])
    ax.xaxis.set_major_locator(MultipleLocator(100))
    ax.xaxis.set_minor_locator(AutoMinorLocator(2))
    ax.yaxis.set_major_locator(MultipleLocator(cfg["major"]))
    ax.yaxis.set_minor_locator(AutoMinorLocator(2))
    ax.tick_params(top=False, right=False)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", color="#D9D9D9", linewidth=0.45, alpha=0.65)
    ax.set_axisbelow(True)


def plot_series(
    ax: mpl.axes.Axes,
    x: np.ndarray,
    y: np.ndarray,
    label: str,
    metric: str,
    color: str,
    x_max: float,
) -> None:
    ax.plot(x, y, color=color, label=label, solid_capstyle="round")
    style_axis(ax, metric, x_max)
    ax.legend(loc=Y_CONFIG[metric]["legend"], handlelength=2.2)


def save_figure(fig: mpl.figure.Figure, stem: str) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_DIR / f"{stem}.pdf", bbox_inches="tight", pad_inches=0.03)
    fig.savefig(OUT_DIR / f"{stem}.svg", bbox_inches="tight", pad_inches=0.03)
    fig.savefig(
        OUT_DIR / f"{stem}.png",
        dpi=600,
        bbox_inches="tight",
        pad_inches=0.03,
    )


def main() -> None:
    configure_style()
    loaded: dict[str, tuple[np.ndarray, np.ndarray]] = {}
    for key, spec in SERIES.items():
        loaded[key] = read_out(ROOT / spec["file"])

    max_iteration = max(values[0][-1] for values in loaded.values())
    x_max = float(math.ceil(max_iteration / 100.0) * 100.0)

    for key, spec in SERIES.items():
        fig, ax = plt.subplots(figsize=(3.35, 2.25), constrained_layout=True)
        x, y = loaded[key]
        plot_series(
            ax,
            x,
            y,
            spec["label"],
            spec["metric"],
            spec["color"],
            x_max,
        )
        save_figure(fig, key)
        plt.close(fig)

    order = ["proposed_cl", "proposed_cd", "pointwise_cl", "pointwise_cd"]
    panel_labels = ["(a)", "(b)", "(c)", "(d)"]
    fig, axes = plt.subplots(2, 2, figsize=(7.1, 4.8), constrained_layout=True)
    for ax, key, panel_label in zip(axes.flat, order, panel_labels):
        spec = SERIES[key]
        x, y = loaded[key]
        plot_series(
            ax,
            x,
            y,
            spec["label"],
            spec["metric"],
            spec["color"],
            x_max,
        )
        ax.text(
            0.01,
            0.98,
            panel_label,
            transform=ax.transAxes,
            ha="left",
            va="top",
            fontsize=8.5,
            fontweight="bold",
        )
    save_figure(fig, "aerodynamic_coefficients_2x2")
    plt.close(fig)

    for key, spec in SERIES.items():
        x, y = loaded[key]
        tail = y[-min(50, len(y)) :]
        print(
            f"{key}: iterations={len(x)}, final={y[-1]:.7f}, "
            f"last-50 mean={tail.mean():.7f}, std={tail.std():.3e}"
        )
    print(f"Saved publication figures to {OUT_DIR}")


if __name__ == "__main__":
    main()
