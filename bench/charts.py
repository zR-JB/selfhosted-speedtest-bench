"""Figures as SVG, one light and one dark file each. A figure is a stack of cards; a row holds one or two of them."""

import math
from collections import namedtuple
from html import escape

WIDTH, GAP, PAD = 900, 14, 20
NAMES, ROW, VALUE, NOTE = 124, 27, 56, 38
THEMES = {
    "light": {"card": "#ffffff", "edge": "#d1d9e0", "ink": "#1f2328", "soft": "#59636e", "grid": "#e8ecf0", "axis": "#a9b4bf", "good": "#1a7f37",
              "tools": ["#1f74d8", "#c27a00", "#0a8a3a", "#8250df", "#d6336c", "#6e7781"]},
    "dark": {"card": "#12171e", "edge": "#2b333d", "ink": "#f0f6fc", "soft": "#9aa4af", "grid": "#222a33", "axis": "#4c5763", "good": "#3fb950",
             "tools": ["#5aa7ff", "#f0a92e", "#2fcf9b", "#b08cff", "#ff6b98", "#a3adb8"]},
}
FAMILIES = ("graphite-meter", "librespeed-go", "librespeed", "librespeed-rust", "openspeedtest", "iperf3")
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"

# value: None if the tool ran without a usable value. points: one per machine. note: shown behind the value, for example how many passes have one.
Cell = namedtuple("Cell", "value points text bold note", defaults=[""])
Column = namedtuple("Column", "heading reference band floor log", defaults=[None, None, None, False])


def _fits(column, value):
    return value > 0 if column.log else column.floor is None or value >= column.floor


def _ticks(low, high, count):
    rough = (high - low) / count
    power = 10 ** math.floor(math.log10(rough))
    step = next(each * power for each in (1, 2, 5, 10) if each * power >= rough * 0.999)
    return [round(index * step, 10) for index in range(math.ceil(low / step - 1e-9), math.floor(high / step + 1e-9) + 1)]


def _number(value, signed=False):
    text = f"{value:,.10f}".rstrip("0").rstrip(".") if value % 1 else f"{value:,.0f}"
    return f"+{text}" if signed and value > 0 else text.replace("-", "−")


class Canvas:
    def __init__(self, theme):
        self.theme, self.parts = THEMES[theme], []

    def color(self, name):
        if name in self.theme:
            return self.theme[name]
        return self.theme["tools"][FAMILIES.index(max((family for family in FAMILIES if name.startswith(family)), key=len))]

    def box(self, x, y, width, height, color, radius=0, opacity=1, edge=None):
        stroke = f' stroke="{self.color(edge)}"' if edge else ""
        self.parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{width:.1f}" height="{height:.1f}" rx="{radius}" '
                          f'fill="{self.color(color)}" fill-opacity="{opacity}"{stroke}/>')

    def text(self, x, y, text, size=14, color="ink", anchor="start", bold=False):
        weight = ' font-weight="600"' if bold else ""
        self.parts.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{self.color(color)}" text-anchor="{anchor}"{weight}>{escape(text)}</text>')

    def line(self, points, color, width=1, opacity=1, dash=None):
        if not points:
            return
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in points)}" fill="none" stroke="{self.color(color)}" stroke-width="{width}" '
                          f'stroke-opacity="{opacity}" stroke-linejoin="round" stroke-linecap="round"{extra}/>')

    def dots(self, points, color, size, opacity=1):
        """Round dots as one path, so that a figure with thousands of them stays small."""
        self.parts.append(f'<path d="{"".join(f"M{x:.1f} {y:.1f}h0" for x, y in points)}" stroke="{self.color(color)}" stroke-width="{size}" '
                          f'stroke-opacity="{opacity}" stroke-linecap="round"/>')


def _swarm(places, size=5.2):
    """Vertical offsets that keep neighbouring dots apart."""
    placed = []
    for x in sorted(places):
        lane = next((lane for lane in (0, -4.6, 4.6, -9.2, 9.2) if all(abs(x - other) >= size or lane != taken for other, taken in placed)), 0)
        placed.append((x, lane))
    return placed


def _card(canvas, x, y, width, height, title, detail):
    canvas.box(x + 0.5, y + 0.5, width - 1, height - 1, "card", 10, edge="edge")
    canvas.text(x + PAD, y + 31, title, 17, bold=True)
    canvas.text(x + PAD, y + 51, detail, 13, "soft")


class Dots:
    """One row per tool and one plot per column. groups: [(name or None, [(label, tool, [Cell or None per column])])]."""

    def __init__(self, title, detail, columns, groups, foot=None):
        self.title, self.detail, self.columns, self.groups, self.foot = title, detail, columns, groups, foot
        self.clipped = any(not _fits(column, point) for _, rows in groups for _, _, cells in rows
                           for column, cell in zip(columns, cells, strict=True) if cell for point in cell.points)
        self.top = 92 if any(column.heading for column in columns) else 72
        self.height = self.top + sum(ROW * len(rows) + (28 if name else 6) for name, rows in groups) + 7 * (len(groups) - 1) + 38 + (24 if foot else 0)

    def draw(self, canvas, x, y, width):
        _card(canvas, x, y, width, self.height, self.title, self.detail)
        count = len(self.columns)
        wide = (width - 2 * PAD - NAMES - 26 * (count - 1)) / count
        lines, spans, at = [], [], y + self.top
        for name, rows in self.groups:
            if name:
                canvas.text(x + PAD, at + 19, name, 13, "soft", bold=True)
            at += 28 if name else 6
            spans.append((at, at + ROW * len(rows)))
            for row in rows:
                lines.append((at + ROW / 2, *row))
                at += ROW
            if name != self.groups[-1][0]:
                at += 7
                canvas.line([(x + PAD, at - 1), (x + width - PAD, at - 1)], "edge")
        for middle, label, _, cells in lines:
            canvas.text(x + PAD, middle + 5, label, 14, bold=all(cell and cell.bold for cell in cells))
        for index, column in enumerate(self.columns):
            self._plot(canvas, column, x + PAD + NAMES + index * (wide + 26), wide, y + self.top, spans, [(middle, tool, cells[index]) for middle, _, tool, cells in lines])
        if self.foot:
            canvas.text(x + PAD, y + self.height - 14, self.foot, 12, "soft")

    def _plot(self, canvas, column, left, wide, top, spans, rows):
        bottom = spans[-1][1]
        cells = [cell for _, _, cell in rows if cell]
        plot = wide - VALUE - (NOTE if any(cell.note for cell in cells) else 0)
        known = [value for cell in cells for value in (cell.value, *cell.points) if value is not None] + [column.reference] * bool(column.reference) + list(column.band or ())
        if column.log:
            known = [value for value in known if value > 0]
        known = known or [1]
        low, high = min(known), max(known)
        if column.log:
            low, high = math.log10(low * 0.8), math.log10(high * 1.15)
            ticks = [each * 10 ** power for power in range(math.floor(low), math.ceil(high)) for each in ((1, 3) if high - low > 1.2 else (1, 2, 5))
                     if low <= math.log10(each * 10 ** power) <= high]
        else:
            low, high = max(min(low, 0), column.floor if column.floor is not None else -math.inf), max(high, 0) or 1
            low, high = low - (high - low) * 0.03 * (low < 0), high + (high - low) * 0.03
            ticks = _ticks(low, high * 1.08, plot // 42)
            high = max(high, ticks[-1])
        at = lambda value: left + (max((math.log10(value) if value > 0 else low) if column.log else value, low) - low) / (high - low) * plot
        ticks = ticks if any(cell.value is not None for cell in cells) else [] if column.log else [0]
        signed = low < 0 and not column.log
        if column.band:
            for start, end in spans:
                canvas.box(at(column.band[0]), start, at(column.band[1]) - at(column.band[0]), end - start, "good", 3, 0.13)
        canvas.text(left, top - 9, column.heading, 13, bold=True)
        for tick in ticks:
            for start, end in spans:
                canvas.line([(at(tick), start), (at(tick), end)], "axis" if tick == 0 else "grid")
            canvas.text(at(tick), bottom + 20, _number(tick, signed), 12, "soft", "middle")
        for middle, tool, cell in rows:
            if not cell or cell.value is None:
                canvas.text(left + 8, middle + 5, cell.text if cell else "not tested", 13, "soft")
                continue
            if not column.log and not signed:
                canvas.box(left, middle - 7, max(at(cell.value) - left, 1), 14, tool, 2, 0.26)
            inside = [point for point in cell.points if _fits(column, point)]
            canvas.dots([(px, middle + lane * 0.8) for px, lane in _swarm(map(at, inside))], tool, 5, 0.62)
            if len(inside) < len(cell.points):
                canvas.text(left + 2, middle + 4.5, f"◂ {len(cell.points) - len(inside)}", 12, tool, bold=True)
            canvas.line([(at(cell.value), middle - 8.5), (at(cell.value), middle + 8.5)], "card", 6)
            canvas.line([(at(cell.value), middle - 8.5), (at(cell.value), middle + 8.5)], tool, 3.2)
            end = left + plot + VALUE
            if cell.bold:
                canvas.box(end - 47, middle - 10.5, 52, 21, tool, 6, 0.2)
            canvas.text(end, middle + 5, cell.text, 14, anchor="end", bold=cell.bold)
            if cell.note:
                canvas.text(end + NOTE, middle + 4.5, cell.note, 11.5, "soft", "end")
        if column.reference:
            for start, end in spans:
                canvas.line([(at(column.reference), start), (at(column.reference), end)], "ink", 1.5, 0.9, "1 4")


class Traces:
    """Speed over the seconds of a transfer on a log scale. columns: [(heading, [(tool, [value per second])], reference values)]."""

    def __init__(self, title, detail, names, columns, window):
        self.title, self.detail, self.names, self.columns, self.window, self.height = title, detail, names, columns, window, 380

    def draw(self, canvas, x, y, width):
        _card(canvas, x, y, width, self.height, self.title, self.detail)
        at = x + PAD
        for tool, name in self.names:
            canvas.line([(at + 1, y + 74), (at + 17, y + 74)], tool, 3)
            canvas.text(at + 25, y + 78.5, name, 13)
            at += 47 + len(name) * 7.1
        canvas.line([(at + 1, y + 74), (at + 17, y + 74)], "ink", 1.6, dash="1 4")
        canvas.text(at + 25, y + 78.5, "iperf3", 13)
        wide = (width - 2 * PAD - 34) / 2
        known = [value for _, series, reference in self.columns for values in [reference, *(line for _, line in series)] for value in values if value] or [1]
        low, high = math.log10(min(known) * 0.85), math.log10(max(known) * 1.15)
        length = max(self.window.stop, *(len(line) for _, series, _ in self.columns for _, line in series))
        top, bottom = y + 122, y + self.height - 40
        up = lambda value: bottom - (math.log10(value) - low) / (high - low) * (bottom - top) if value else bottom
        for index, (heading, series, reference) in enumerate(self.columns):
            left, right = x + PAD + 32 + index * (wide + 34), x + PAD + wide + index * (wide + 34)
            along = lambda second: left + second / length * (right - left)
            points = lambda line: [(along(second + 0.5), up(value)) for second, value in enumerate(line)]
            canvas.text(left, top - 12, heading, 13, bold=True)
            canvas.box(along(self.window.start), top, along(self.window.stop) - along(self.window.start), bottom - top, "axis", 2, 0.22)
            canvas.text(along((self.window.start + self.window.stop) / 2), top + 15, "compared", 10.5, "soft", "middle")
            for tick in [each * 10 ** power for power in range(5) for each in (1, 2, 5)]:
                if low <= math.log10(tick) <= high:
                    canvas.line([(left, up(tick)), (right, up(tick))], "grid")
                    canvas.text(left - 8, up(tick) + 4, _number(tick), 12, "soft", "end")
            canvas.line([(left, bottom), (right, bottom)], "axis")
            for second in range(0, length + 1, 2):
                last = second + 2 > length
                canvas.text(along(second), bottom + 20, f"{second} s" if last else str(second), 12, "soft", "end" if last else "middle")
            canvas.line(points(reference), "ink", 1.6, dash="1 4")
            for tool, line in reversed(series):
                canvas.line(points(line), "card", 5.5)
                canvas.line(points(line), tool, 2.8)
                canvas.dots(points(line)[-1:], tool, 7)


class Lines:
    """One value per run. series: [(label, tool, [value or None per run], text)]. Lines break before run `split`."""

    def __init__(self, title, detail, dates, split, series):
        self.title, self.detail, self.dates, self.split, self.series, self.height = title, detail, dates, split, series, 306

    def draw(self, canvas, x, y, width):
        _card(canvas, x, y, width, self.height, self.title, self.detail)
        left, right, top, bottom = x + PAD + 30, x + width - 172, y + 82, y + self.height - 40
        known = [value for _, _, values, _ in self.series for value in values if value is not None]
        most = max(known, default=0) * 1.05 or 1
        ticks = _ticks(0, most, 5)
        high = max(most, ticks[-1])
        up = lambda value: bottom - value / high * (bottom - top)
        shift = 1.4 if self.split else 0
        along = lambda run: left + 8 + (run + (shift if self.split and run >= self.split else 0)) * (right - left - 16) / max(len(self.dates) - 1 + shift, 1)
        for tick in ticks:
            canvas.line([(left, up(tick)), (right, up(tick))], "axis" if tick == 0 else "grid")
            canvas.text(left - 8, up(tick) + 4, _number(tick), 12, "soft", "end")
        shown = []
        for run in reversed(range(len(self.dates))):
            if not shown or along(shown[-1]) - along(run) > 52:
                shown.append(run)
                canvas.text(along(run), bottom + 20, self.dates[run], 12, "soft", "middle")
        if self.split:
            middle = (along(self.split - 1) + along(self.split)) / 2
            canvas.line([(middle, top - 6), (middle, bottom)], "soft", 1.2, dash="3 4")
        for _, tool, values, _ in reversed(self.series):
            for part in (range(self.split), range(self.split, len(values))) if self.split else (range(len(values)),):
                points = [(along(run), up(values[run])) for run in part if values[run] is not None]
                if len(points) > 1:
                    canvas.line(points, tool, 2.2)
                canvas.dots(points, tool, 5.4)
        ends = sorted([up(next(value for value in reversed(values) if value is not None)), label, tool, text] for label, tool, values, text in self.series)
        spots = [end[0] for end in ends]
        for index in range(1, len(spots)):
            spots[index] = max(spots[index], spots[index - 1] + 19)
        spots[-1:] = [min(spot, bottom + 2) for spot in spots[-1:]]
        for index in reversed(range(len(spots) - 1)):
            spots[index] = min(spots[index], spots[index + 1] - 19)
        for spot, (at, label, tool, text) in zip(spots, ends, strict=True):
            canvas.line([(right - 3, at), (right + 10, spot)], tool, 1.2, 0.8)
            canvas.text(right + 15, spot + 4.5, label, 13)
            canvas.text(x + width - PAD, spot + 4.5, text, 13, anchor="end", bold=True)


def figure(stem, rows, key=()):
    """rows: lists of one or two cards. key: which marks the legend above the cards explains."""
    head = 30 if key else 0
    height = head + sum(max(card.height for card in row) + GAP for row in rows) - GAP
    for theme in THEMES:
        canvas, x, y = Canvas(theme), 4, head
        for kind, label in key:
            if kind == "machine":
                canvas.dots([(x + 3, 13), (x + 10, 10), (x + 15, 15)], "soft", 5, 0.8)
            elif kind == "typical":
                canvas.line([(x + 9, 5), (x + 9, 21)], "ink", 3.2)
            elif kind == "iperf3":
                canvas.line([(x + 9, 5), (x + 9, 21)], "ink", 1.5, dash="1 4")
            elif kind == "band":
                canvas.box(x, 5, 18, 16, "good", 2, 0.25)
            elif kind == "below":
                canvas.text(x, 18, "◂ 2", 12, bold=True)
            elif kind == "split":
                canvas.line([(x + 9, 5), (x + 9, 21)], "soft", 1.2, dash="3 4")
            elif kind == "lead":
                canvas.box(x - 6, 2.5, 26, 21, "graphite-meter", 6, 0.22)
                canvas.text(x + 7, 18, "1.0", 13, anchor="middle", bold=True)
            canvas.text(x + 27, 17.5, label, 13, "soft")
            x += 50 + len(label) * 6.1
        for row in rows:
            wide = (WIDTH - GAP * (len(row) - 1)) / len(row)
            for card in row:
                card.height = max(each.height for each in row)
            for index, card in enumerate(row):
                card.draw(canvas, index * (wide + GAP), y, wide)
            y += row[0].height + GAP
        with open(f"{stem}-{theme}.svg", "w") as file:
            file.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {height}" font-family="{FONT}" style="font-variant-numeric:tabular-nums">\n'
                       + "\n".join(canvas.parts) + "\n</svg>\n")
