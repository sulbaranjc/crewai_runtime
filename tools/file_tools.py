import os
import subprocess
from crewai.tools import tool

BASE_DIR = os.path.abspath("./workspace")


def safe_path(path: str) -> str:
    full_path = os.path.abspath(os.path.join(BASE_DIR, path))
    if not full_path.startswith(BASE_DIR):
        raise ValueError("Acceso fuera del workspace no permitido.")
    return full_path


@tool("create_folder")
def create_folder(folder_name: str) -> str:
    """Crea una carpeta dentro del workspace."""
    path = safe_path(folder_name)
    os.makedirs(path, exist_ok=True)
    return f"Carpeta creada en {path}"


@tool("create_file")
def create_file(file_name: str, content: str = "") -> str:
    """Crea un archivo dentro del workspace con contenido opcional."""
    path = safe_path(file_name)
    with open(path, "w") as f:
        f.write(content)
    return f"Archivo creado en {path}"


@tool("run_command")
def run_command(command: str) -> str:
    """Ejecuta un comando permitido dentro del workspace."""
    allowed_commands = ["ls", "pwd", "whoami"]
    cmd_parts = command.split()

    if cmd_parts[0] not in allowed_commands:
        return "Comando no permitido."

    result = subprocess.run(
        cmd_parts,
        cwd=BASE_DIR,
        capture_output=True,
        text=True
    )

    return result.stdout or result.stderr