import argparse
import subprocess
import tempfile
import os

def main():
    parser = argparse.ArgumentParser(description="Check repository compliance")
    parser.add_argument("repo", help="Repository URL (e.g., https://github.com/user/repo)")
    args = parser.parse_args()
    repo = args.repo

    results = []

    # Paso 1: Es un repositorio git válido
    try:
        result = subprocess.run(["git", "ls-remote", repo], capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            results.append("Paso 1: Cumple - Es un repositorio git válido")
        else:
            results.append("Paso 1: No cumple - No es un repositorio git válido")
    except:
        results.append("Paso 1: No cumple - Error al verificar repositorio")

    # Paso 2: Existe la rama main
    try:
        result = subprocess.run(["git", "ls-remote", "--heads", repo, "main"], capture_output=True, text=True, timeout=10)
        if result.returncode == 0 and result.stdout.strip():
            results.append("Paso 2: Cumple - La rama main existe")
        else:
            results.append("Paso 2: No cumple - La rama main no existe")
    except:
        results.append("Paso 2: No cumple - Error al verificar rama main")

    # Paso 3: Existe la rama feature en remoto
    try:
        result = subprocess.run(["git", "ls-remote", "--heads", repo, "feature"], capture_output=True, text=True, timeout=10)
        if result.returncode == 0 and result.stdout.strip():
            results.append("Paso 3: Cumple - La rama feature existe en remoto")
        else:
            results.append("Paso 3: No cumple - La rama feature no existe en remoto")
    except:
        results.append("Paso 3: No cumple - Error al verificar rama feature")

    # Paso 4: Existe file1.txt en main
    try:
        with tempfile.TemporaryDirectory() as tmpdir:
            subprocess.run(["git", "clone", "--depth", "1", "--branch", "main", repo, tmpdir], check=True, capture_output=True, timeout=30)
            if os.path.exists(os.path.join(tmpdir, "file1.txt")):
                results.append("Paso 4: Cumple - file1.txt existe en main")
            else:
                results.append("Paso 4: No cumple - file1.txt no existe en main")
    except:
        results.append("Paso 4: No cumple - Error al verificar file1.txt en main")

    # Imprimir resultados
    for res in results:
        print(res)

    # Verificar si todos cumplen
    all_pass = all("Cumple" in res for res in results)
    if all_pass:
        print("Resultado: El repositorio cumple con todos los pasos")
        return 0
    else:
        print("Resultado: El repositorio no cumple con todos los pasos")
        return 1

if __name__ == "__main__":
    exit(main())