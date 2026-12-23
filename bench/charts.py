import textwrap
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# Layout is in CSS pixels at the width the README shows the image.
WIDTH = 700
MARGIN = 6
LABELS = 172
ROW = 31
THEMES = {
    "light": {"surface": "#ffffff", "ink": "#1f2328", "muted": "#59636e", "grid": "#d8dee4",
              "tools": ["#257de0", "#008a17", "#eda100", "#7b1fa2", "#e0457b", "#6e7781"]},
    "dark": {"surface": "#0d1117", "ink": "#f0f6fc", "muted": "#a3adb8", "grid": "#30363d",
             "tools": ["#4c9bf5", "#00b894", "#d28e05", "#8a4fe0", "#c93a5a", "#7d8590"]},
}
SLOTS = {"graphite-meter": 0, "graphite-meter-client": 0, "librespeed": 1, "librespeed-cli": 1, "librespeed-go": 2,
         "librespeed-rust": 3, "openspeedtest": 4, "iperf3": 5}
plt.rcParams["font.family"] = "DejaVu Sans"


def _canvas(height, theme, title, subtitle):
    figure = plt.figure(figsize=(WIDTH / 100, height / 100), facecolor=theme["surface"])
    page = figure.add_axes((0, 0, 1, 1), xlim=(0, WIDTH), ylim=(height, 0))
    page.axis("off")
    y = 27
    for line in title.split("\n"):
        _text(page, MARGIN, y, line, theme["ink"], size=21, weight="bold")
        y += 27
    for line in subtitle.split("\n"):
        _text(page, MARGIN, y, line, theme["muted"])
        y += 20
    return figure, page


def _text(axes, x, y, text, color, size=15, **style):
    axes.text(x, y, text, color=color, fontsize=size * 0.72, va="baseline", **style)


def _headed(title, subtitle):
    title, subtitle = textwrap.fill(title, 55), textwrap.fill(subtitle, 90)
    return title, subtitle, 30 + 27 * (title.count("\n") + 1) + 20 * (subtitle.count("\n") + 1)


def _save(figure, stem, name):
    figure.savefig(f"{stem}-{name}.png", dpi=240, facecolor=figure.get_facecolor())
    plt.close(figure)


def bars(stem, title, subtitle, names, columns, *, shared_scale):
    """names maps tool to label. Each column is (heading, {tool: value}, {tool: label}, tools to print bold)."""
    title, subtitle, top = _headed(title, subtitle)
    pane = (WIDTH - LABELS - MARGIN) / len(columns)
    scales = [[*values.values(), 0] for _, values, _, _ in columns]
    if shared_scale:
        scales = [sum(scales, [])] * len(columns)
    for theme_name, theme in THEMES.items():
        figure, page = _canvas(top + 26 + ROW * len(names) + 18, theme, title, subtitle)
        for index, tool in enumerate(names):
            _text(page, MARGIN, top + 26 + ROW * (index + 0.5) + 5, names[tool], theme["ink"])
        for index, ((heading, values, labels, best), scale) in enumerate(zip(columns, scales, strict=True)):
            low, high = min(scale), max(scale)
            room = 62
            unit = (pane - room * (1 + (low < 0)) - 14) / (high - low)
            zero = LABELS + pane * index + (room if low < 0 else 0) - low * unit
            _text(page, LABELS + pane * index, top + 15, heading, theme["muted"], weight="bold")
            for row, tool in enumerate(names):
                if tool not in values:
                    continue
                y, length = top + 26 + ROW * (row + 0.5), values[tool] * unit
                page.add_patch(Rectangle((zero, y - 9), length, 18, color=theme["tools"][SLOTS[tool]], linewidth=0))
                side = -1 if round(length) < 0 else 1
                _text(page, zero + length + 6 * side, y + 5, labels[tool], theme["ink"], ha="left" if side > 0 else "right",
                      weight="bold" if tool in best else "normal")
            page.plot([zero, zero], [top + 26, top + 26 + ROW * len(names)], color=theme["muted"], linewidth=1)
        _save(figure, stem, theme_name)


def lines(stem, title, subtitle, names, series, days, *, changed_at, digits, relative=False):
    """One line per tool over the published runs, broken where the bench began to measure differently."""
    label = (lambda value: f"{value:+.0f} %" if round(value) else "0 %") if relative else f"{{:.{digits}f}}".format
    title, subtitle, top = _headed(title, subtitle)
    left, right = (72, 236) if relative else (40, 218)
    height, last = top + 330, len(days) - 1
    known = [value for values in series.values() for value in values if value is not None]
    highest, lowest = max(known) * 1.08, min(0, min(known) * 1.08)
    for theme_name, theme in THEMES.items():
        figure, _ = _canvas(height, theme, title, subtitle)
        plot = figure.add_axes((left / WIDTH, 34 / height, (WIDTH - left - right) / WIDTH, (height - top - 62) / height),
                               facecolor="none", xlim=(-0.4, last + 0.4), ylim=(lowest, highest))
        plot.spines[:].set_visible(False)
        plot.grid(axis="y", color=theme["grid"], linewidth=0.8)
        plot.set_axisbelow(True)
        plot.tick_params(length=0, labelsize=14 * 0.72, labelcolor=theme["muted"], pad=7)
        plot.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(5))
        if relative:
            plot.yaxis.set_major_formatter(lambda value, _: label(value))
        shown = [index for index in range(0, last, 5) if last - index > 2] + [last]
        plot.set_xticks(shown, [datetime.fromisoformat(days[index]).strftime("%d.%m.") for index in shown])
        for tool, values in reversed(series.items()):
            for part in (slice(0, changed_at), slice(changed_at, None)):
                points = [(index, value) for index, value in list(enumerate(values))[part] if value is not None]
                plot.plot([index for index, _ in points], [value for _, value in points],
                          color=theme["tools"][SLOTS[tool]], linewidth=2.2, marker="o", markersize=4.5,
                          markeredgecolor=theme["surface"], markeredgewidth=0.8)
        if 0 < changed_at <= last:
            plot.axvline(changed_at - 0.5, color=theme["muted"], linewidth=1.2, linestyle=(0, (4, 3)))
            plot.text(changed_at - 0.7, highest, "measurement changed", color=theme["muted"], fontsize=14 * 0.72, ha="right")
        ends = sorted((values[last], tool) for tool, values in series.items() if values[last] is not None)
        gap = (highest - lowest) * 21 / (height - top - 62)
        places = [value for value, _ in ends]
        for index in range(1, len(places)):
            places[index] = max(places[index], places[index - 1] + gap)
        for index in reversed(range(len(places))):
            places[index] = min(places[index], highest - gap * (len(places) - 1 - index))
        for (value, tool), place in zip(ends, places, strict=True):
            plot.plot([last + 0.2, last + 1], [value, place], color=theme["tools"][SLOTS[tool]], linewidth=1.6, clip_on=False)
            plot.text(last + 1.2, place, f"{label(value)}  {names[tool]}", color=theme["ink"], fontsize=15 * 0.72,
                      va="center_baseline")
        _save(figure, stem, theme_name)
