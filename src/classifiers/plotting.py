"""Plotly output that adapts to the Quarto format being rendered.

HTML pages get the interactive figure. Everything else gets a static SVG:
PDF cannot run JavaScript, and cells embedded into slide decks (which Quarto
renders as "ipynb") lose HTML outputs on the way.

Format detection reads the environment Quarto sets when it starts a kernel,
so it needs `execute: daemon: false` (set in _quarto.yml).
"""

import json
import os

import plotly.graph_objects as go
import plotly.io as pio
from IPython.display import SVG, display

INTERACTIVE_FORMATS = ("html", "revealjs")

# Series colours, used in this order. NEUTRAL is for reference lines.
COLORS = ["#257de0", "#f47230", "#00b894"]
NEUTRAL = "#8a8a8a"

pio.templates["classifiers"] = go.layout.Template(layout={"colorway": COLORS})
pio.templates.default = "plotly_white+classifiers"


def output_format() -> str:
    """Pandoc target of the current Quarto render, or "html" outside Quarto."""
    info_path = os.environ.get("QUARTO_EXECUTE_INFO")
    if not info_path or not os.path.exists(info_path):
        return "html"
    with open(info_path) as f:
        return json.load(f)["format"]["pandoc"].get("to", "html")


def show(fig: go.Figure, width: int = 700, height: int = 450) -> None:
    """Display `fig` interactively where possible, as a static SVG otherwise."""
    fig.update_layout(width=None, height=height, margin={"t": 40, "r": 10, "b": 40, "l": 50})
    if output_format().startswith(INTERACTIVE_FORMATS):
        fig.show()
    else:
        display(SVG(fig.to_image(format="svg", width=width, height=height)))
