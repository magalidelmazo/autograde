# Autograde

A CLI tool to check if a GitHub repository complies with specific conditions.

## Installation

Use uv to install:

```bash
uv pip install -e ".[dev]"
```

## Usage

```bash
uv run autograde https://github.com/user/repo
```

The tool will check the following conditions and report the status of each:

1. The repository is a valid git repository
2. The `main` branch exists
3. The `feature` branch exists in remote
4. `file1.txt` exists in the `main` branch

Output example:

```
Paso 1: Cumple - Es un repositorio git válido
Paso 2: Cumple - La rama main existe
Paso 3: No cumple - La rama feature no existe en remoto
Paso 4: No cumple - file1.txt no existe en main
Resultado: El repositorio no cumple con todos los pasos
```

If all conditions are met, it prints "Resultado: El repositorio cumple con todos los pasos" and exits with code 0. Otherwise, it prints "Resultado: El repositorio no cumple con todos los pasos" and exits with code 1.