"""
Project figure style and fixed category colors (course Prompt 7.1).

Every later figure script loads this file with:
    from project_style import use_style, COLORS, ORDER
    use_style()

Run this file on its own to:
  1. save the colors for the HTML report in output/palette.json
  2. check every color set for color-vision deficiency and print the results
  3. save a sample figure, output/figures/style_sample.png and .pdf
"""
import json
from itertools import combinations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- the look
INK = "#191919"        # main text
INK_SOFT = "#666666"   # axis ticks, captions
GRID = "#e7e7e7"       # light gridlines
SURFACE = "#ffffff"    # white background
MISSING = "#a3a3a3"    # gray for "not known" in every variable
MISSING_HATCH = "///"  # ...always drawn with diagonal white stripes, because
                       # the gray alone is too close to placement 0.5-0.6
                       # for red-weak vision (difference 3.1, need 6)
STRIPE = SURFACE       # stripe color (white)
# One color for a single measure that is not a category: the share in the top half (figure 8).
# Olive, chosen 2026-12-13 in place of gray (gray means "missing" in this project).
# Light olive for the bars, dark olive for the one bar being pointed out.
SHARE = "#b5bf7a"
SHARE_DARK = "#6b7a1f"
# Two-sided scale for correlations, -1 to +1 (figure 12). Chosen 2026-12-16 (option A of three):
# blue = negative, red = positive, darker = stronger; the middle (0) is near-white, not gray,
# because gray means "missing". The arms reuse the average-past-placement blues and reds.
CORR_NEG = ["#0f4a96", "#257de0", "#84b9f3"]   # -1 ... toward 0 (dark to light)
CORR_MID = "#f7f7f7"
CORR_POS = ["#f39891", "#d74040", "#8d181d"]   # toward 0 ... +1 (light to dark)
CORRELATION = CORR_NEG + [CORR_MID] + CORR_POS

# ---------------------------------------------------------------- the colors
# Category names match the labels in scripts/18_explore.py and the q-tables.
COLORS = {
    # gender: two unordered categories -> two very different hues
    "gender": {
        "Female": "#cf550d",   # orange
        "Male": "#6a4ce2",     # violet
    },
    # age groups: ordered -> viridis (green, teal, blue, indigo, purple), light = young,
    # dark = old. Chosen 2026-12-13 in place of one green: each age is a different hue as
    # well as a different lightness, so five lines are easier to tell apart.
    "age_band": {
        "under 30": "#5ec962",
        "30-39": "#1fa088",
        "40-49": "#2c728e",
        "50-59": "#424086",
        "60+": "#440154",
    },
    # average past placement in tenths: 0 = always first, 1 = always last.
    # Two-sided: blue = better than the middle (top half), red = worse;
    # darker = farther from 0.5.
    "avg_tenth": {
        "0.0-0.1": "#0f4a96",
        "0.1-0.2": "#1b64be",
        "0.2-0.3": "#257de0",
        "0.3-0.4": "#519ced",
        "0.4-0.5": "#84b9f3",
        "0.5-0.6": "#f39891",
        "0.6-0.7": "#e96c66",
        "0.7-0.8": "#d74040",
        "0.8-0.9": "#b52c2e",
        "0.9-1.0": "#8d181d",
    },
}
ORDER = {var: list(cats) for var, cats in COLORS.items()}
KIND = {"gender": "unordered", "age_band": "ordered", "avg_tenth": "two-sided"}
TITLES = {"gender": "Gender", "age_band": "Age group (years)",
          "avg_tenth": "Average past placement (0 = first, 1 = last)"}


def missing_style():
    """Settings for any bar or area that shows missing values:
    ax.bar(x, y, **missing_style())"""
    return {"facecolor": MISSING, "hatch": MISSING_HATCH, "edgecolor": STRIPE,
            "linewidth": 0}


def use_style():
    """Set the one look shared by every figure."""
    plt.rcParams.update({
        "figure.figsize": (6.5, 4.0),        # report width, in inches
        "figure.dpi": 100,
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "savefig.facecolor": SURFACE,
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "axes.titlesize": 14,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.labelsize": 12,
        "xtick.labelsize": 11,
        "ytick.labelsize": 11,
        "legend.fontsize": 11,
        "legend.frameon": False,
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": INK_SOFT,
        "xtick.color": INK_SOFT,
        "ytick.color": INK_SOFT,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        "lines.linewidth": 2,
        "lines.markersize": 7,
        "pdf.fonttype": 42,
        "hatch.linewidth": 1.5,              # stripes thick enough to see
    })


# ---------------------------------------------------------------- color checks
# Machado, Oliveira and Fernandes (2009) simulation of full color-vision
# deficiency; differences measured in OKLab x 100 (the same method and
# thresholds as the dataviz skill's validate_palette.js).
MACHADO = {
    "protan": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216],
               [-0.003882, -0.048116, 1.051998]],
    "deutan": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413],
               [-0.011820, 0.042940, 0.968881]],
    "tritan": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602],
               [0.004733, 0.691367, 0.303900]],
}


def _linear(hex_color):
    c = np.array([int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def _oklab(lin):
    lms = np.cbrt(np.array([[0.4122214708, 0.5363325363, 0.0514459929],
                            [0.2119034982, 0.6806995451, 0.1073969566],
                            [0.0883024619, 0.2817188376, 0.6299787005]]) @ lin)
    return np.array([[0.2104542553, 0.7936177850, -0.0040720468],
                     [1.9779984951, -2.4285922050, 0.4505937099],
                     [0.0259040371, 0.7827717662, -0.8086757660]]) @ lms


def simulate(hex_color, kind):
    """The color as seen with a full deficiency of one cone type."""
    lin = np.clip(np.array(MACHADO[kind]) @ _linear(hex_color), 0, 1)
    s = np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * lin ** (1 / 2.4) - 0.055)
    return tuple(np.clip(s, 0, 1))


def difference(a, b, kind=None):
    la = _linear(a) if kind is None else np.clip(np.array(MACHADO[kind]) @ _linear(a), 0, 1)
    lb = _linear(b) if kind is None else np.clip(np.array(MACHADO[kind]) @ _linear(b), 0, 1)
    return 100 * np.linalg.norm(_oklab(la) - _oklab(lb))


def lightness(hex_color):
    return _oklab(_linear(hex_color))[0]


def contrast(a, b=SURFACE):
    lum = [0.2126 * r + 0.7152 * g + 0.0722 * bl for r, g, bl in (_linear(a), _linear(b))]
    hi, lo = max(lum), min(lum)
    return (hi + 0.05) / (lo + 0.05)


def check_palette():
    """Print a pass/fail line for every color set. Returns True if all pass."""
    all_ok = True
    for var, cats in COLORS.items():
        names, hexes = list(cats), list(cats.values())
        print(f"\n{var} ({KIND[var]}, {len(hexes)} colors)")
        if KIND[var] == "unordered":
            # every pair must stay apart for normal, red-weak and green-weak eyes
            for (n1, h1), (n2, h2) in combinations(zip(names, hexes), 2):
                normal = difference(h1, h2)
                cvd = min(difference(h1, h2, "protan"), difference(h1, h2, "deutan"))
                tri = difference(h1, h2, "tritan")
                ok = normal >= 15 and cvd >= 8
                all_ok &= ok
                print(f"  {n1} vs {n2}: normal {normal:.1f}, red/green-weak {cvd:.1f}, "
                      f"blue-weak {tri:.1f} -> {'PASS' if ok else 'FAIL'}")
        else:
            # ordered: each arm must get steadily darker in even, visible steps
            arms = [hexes] if KIND[var] == "ordered" else [hexes[:5][::-1], hexes[5:]]
            for arm in arms:
                L = [lightness(h) for h in arm]
                steps = np.diff(L)
                ok = bool(np.all(steps < -0.06)) and contrast(arm[0]) >= 2.0
                all_ok &= ok
                print(f"  lightness {' > '.join(f'{x:.2f}' for x in L)}; smallest step "
                      f"{-steps.max():.2f} (need 0.06); lightest vs white "
                      f"{contrast(arm[0]):.2f}:1 (need 2.0) -> {'PASS' if ok else 'FAIL'}")
            # neighbours must still differ under every deficiency
            worst = min(min(difference(a, b, k) for k in MACHADO)
                        for a, b in zip(hexes, hexes[1:]))
            ok = worst >= 6
            all_ok &= ok
            print(f"  smallest neighbour difference under any deficiency {worst:.1f} "
                  f"(need 6) -> {'PASS' if ok else 'FAIL'}")
    # the correlation scale: each arm steps away from the middle in even, visible steps,
    # neighbours differ under every deficiency, and the two ends stay apart
    print(f"\ncorrelation (two-sided scale, {len(CORRELATION)} colors)")
    for arm in (CORR_NEG[::-1], CORR_POS):
        L = [lightness(CORR_MID)] + [lightness(h) for h in arm]
        steps = np.diff(L)
        ok = bool(np.all(steps < -0.06))
        all_ok &= ok
        print(f"  lightness {' > '.join(f'{x:.2f}' for x in L)}; smallest step "
              f"{-steps.max():.2f} (need 0.06) -> {'PASS' if ok else 'FAIL'}")
    worst = min(min(difference(a, b, k) for k in MACHADO) for a, b in zip(CORRELATION, CORRELATION[1:]))
    ends = min(difference(CORR_NEG[0], CORR_POS[-1], k) for k in ("protan", "deutan"))
    ok = worst >= 6 and ends >= 8 and difference(CORR_NEG[0], CORR_POS[-1]) >= 15
    all_ok &= ok
    print(f"  smallest neighbour difference under any deficiency {worst:.1f} (need 6); ends "
          f"red/green-weak {ends:.1f} (need 8) -> {'PASS' if ok else 'FAIL'}")
    print(f"\nGray for missing values {MISSING}: contrast vs white {contrast(MISSING):.2f}:1")
    name, hx, kind, d = min(((n, h, k, difference(MISSING, h, k))
                             for c in COLORS.values() for n, h in c.items()
                             for k in (None, "protan", "deutan", "tritan")),
                            key=lambda t: t[3])
    print(f"  closest category: {name} ({kind or 'normal'} vision), difference {d:.1f}; "
          f"{'stripes needed and used' if d < 6 else 'no stripes needed'} ({MISSING_HATCH})")
    print("All color sets pass." if all_ok else "At least one color set FAILED.")
    return all_ok


def save_palette_json():
    out = {"surface": SURFACE, "ink": INK, "ink_soft": INK_SOFT, "grid": GRID,
           "missing": MISSING, "missing_pattern": "diagonal white stripes",
           "share": SHARE, "share_dark": SHARE_DARK,
           "correlation": {"stops": CORRELATION, "from": -1, "to": 1},
           "font_family": "DejaVu Sans, Verdana, sans-serif",
           "colors": COLORS, "order": ORDER}
    path = ROOT / "output" / "palette.json"
    path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"Saved {path.relative_to(ROOT)}")


def sample_figure():
    """Every category as a swatch, seen with normal vision and three deficiencies."""
    views = [("Normal vision", None), ("Red-weak\n(protan)", "protan"),
             ("Green-weak\n(deutan)", "deutan"), ("Blue-weak\n(tritan)", "tritan")]
    rows = []
    for var in COLORS:
        rows.append(("title", TITLES[var]))
        rows += [("swatch", name, hx) for name, hx in COLORS[var].items()]
    rows += [("title", "Not known (any variable)"), ("swatch", "Missing", MISSING)]

    fig, ax = plt.subplots(figsize=(6.5, 0.27 * len(rows) + 0.8))
    ax.set_xlim(0, 5)
    ax.set_ylim(len(rows), -1)
    ax.axis("off")
    for j, (label, _) in enumerate(views):
        ax.text(1.5 + j * 0.9, -0.6, label, ha="center", va="center", fontsize=10,
                color=INK_SOFT)
    for i, row in enumerate(rows):
        if row[0] == "title":
            ax.text(0, i + 0.1, row[1], fontsize=11, fontweight="bold", va="center")
            continue
        _, name, hx = row
        ax.text(0.1, i, name, fontsize=10.5, va="center")
        for j, (_, kind) in enumerate(views):
            color = hx if kind is None else simulate(hx, kind)
            ax.add_patch(plt.Rectangle((1.12 + j * 0.9, i - 0.4), 0.76, 0.8,
                                       facecolor=color, edgecolor=SURFACE, linewidth=2,
                                       hatch=MISSING_HATCH if hx == MISSING else None))
    ax.set_title("Project colors: one fixed color per category", pad=22)
    fig.text(0, 0.005, "Simulation: Machado, Oliveira and Fernandes (2009), full severity. "
             "Source: scripts/project_style.py", fontsize=8.5, color=INK_SOFT)
    for ext in ("png", "pdf"):
        path = ROOT / "output" / "figures" / f"style_sample.{ext}"
        fig.savefig(path)
        print(f"Saved {path.relative_to(ROOT)}")
    plt.close(fig)


if __name__ == "__main__":
    use_style()
    check_palette()
    save_palette_json()
    sample_figure()
