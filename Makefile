.PHONY: setup preview render fresh clean lint

setup:      ## install Python, dependencies and Quarto into .venv
	uv sync

preview:    ## live-reloading site at localhost
	uv run quarto preview

render:     ## build every page, PDF and deck into _site/
	uv run quarto render

fresh:      ## re-run every notebook, ignoring cached results
	rm -rf _freeze .quarto/embed
	uv run quarto render

clean:
	rm -rf _site _freeze .quarto

lint:
	uv run ruff check src
	uv run ruff format --check src
