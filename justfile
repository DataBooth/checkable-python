# Cross-platform recipes (macOS / Linux / Windows with just + uv)

set windows-shell := ["powershell.exe", "-NoLogo", "-Command"]
set shell := ["bash", "-cu"]

default:
    @just --list

setup:
    uv sync

test:
    uv run pytest -q

lint:
    uv run ruff check .
    uv run ruff format --check .

typecheck:
    uv run ty check

format:
    uv run ruff format .
    uv run ruff check --fix .

check: lint typecheck test

hooks:
    prek run --all-files

ci: check
