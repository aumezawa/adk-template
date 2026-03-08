# How to create a new project


## Required Environment

  - Python 3.14 or later
  - uv

## Setup project

for Windows
```shell
python -m venv .venv
./venv/Script/Activate.ps1

uv sync
```

## Run server

```shell
uv run adk web --port <Port> ./app/agents
```
