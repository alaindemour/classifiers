# Binary classifiers

Notebooks exploring the math and machine learning of binary classifiers.
Each notebook is the single source for an interactive web page, a static PDF
and the figures used in slide decks.

## Setup

Requires [uv](https://docs.astral.sh/uv/). Everything else, including Python
and Quarto, is installed into `.venv`:

```sh
make setup     # uv sync
make preview   # live-reloading site
make render    # build everything into _site/
```

## Layout

| Path | Contents | Output |
| --- | --- | --- |
| `notebooks/` | The source of truth: prose, math and code | Interactive HTML page and PDF (Typst) |
| `slides/` | Thin decks that embed labelled cells from notebooks | reveal.js |
| `live/` | Pages whose Python runs in the reader's browser (quarto-live) | HTML only |
| `src/classifiers/` | Shared helpers: datasets, plotting | Importable as `classifiers` |

## Conventions

- **Start each notebook with `jupyter: python3`** in its header. Quarto only
  reads the kernel from the notebook itself, and without it may pick an
  unrelated kernel registered on your machine.
- **Display Plotly figures with `classifiers.show(fig)`**, not `fig.show()`.
  It gives web pages the interactive figure and gives PDFs and slides a static
  SVG of the same figure.
- **Label any cell a deck might reuse** (`#| label: fig-roc`), then pull it into
  a deck with `{{< embed ../notebooks/NAME.qmd#fig-roc >}}`.
- **Results are cached** in `_freeze/` and a notebook re-runs only when its own
  source changes. After editing `src/classifiers/`, run `make fresh`.
- **Use `live/` sparingly**: those pages download a Python runtime into the
  browser, and only packages listed under `pyodide: packages:` are available.
