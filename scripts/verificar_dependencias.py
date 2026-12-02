
import re
import sys
from pathlib import Path

NUCLEO = Path("src/nucleo")
PROHIBIDOS = [
    "src.adaptadores",
    "src.contenedor",
    "src.configuracion",
    "fastapi",
    "starlette",
    "sqlalchemy",
    "jinja2",
    "qrcode",
    "uvicorn",
]
PATRON = re.compile(r"^\s*(?:from|import)\s+([\w.]+)", re.MULTILINE)


def violaciones() -> list[str]:
    errores = []
    for archivo in NUCLEO.rglob("*.py"):
        for modulo in PATRON.findall(archivo.read_text(encoding="utf-8")):
            if any(modulo.startswith(p) for p in PROHIBIDOS):
                errores.append(f"{archivo}: importa {modulo}")
    return errores


if __name__ == "__main__":
    errores = violaciones()
    print("\n".join(errores) or "OK: el núcleo no depende de adaptadores.")
    sys.exit(1 if errores else 0)
