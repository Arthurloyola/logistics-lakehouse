"""Smoke test da Fase 0: valida a conexão com o Postgres e o acesso ao lake."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import psycopg
from dotenv import load_dotenv

LAYERS = ("bronze", "silver", "gold")


def check_postgres() -> str:
    """Conecta no warehouse e retorna a versão do servidor."""
    with psycopg.connect(
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5433")),
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=5,
    ) as conn:
        row = conn.execute("SELECT version()").fetchone()
    return row[0].split(",")[0] if row else "desconhecida"


def check_lake(root: Path) -> list[Path]:
    """Garante que as camadas do lake existem e aceitam escrita."""
    checked: list[Path] = []
    for layer in LAYERS:
        path = root / layer
        path.mkdir(parents=True, exist_ok=True)
        probe = path / ".write_probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        checked.append(path)
    return checked


def main() -> int:
    load_dotenv()
    ok = True

    try:
        print(f"[ok]   Postgres: {check_postgres()}")
    except KeyError as exc:
        print(f"[erro] Variável ausente no .env: {exc}")
        ok = False
    except psycopg.OperationalError as exc:
        print(f"[erro] Postgres indisponível: {str(exc).strip().splitlines()[0]}")
        ok = False

    try:
        for path in check_lake(Path(os.getenv("LAKE_ROOT", "data/lake"))):
            print(f"[ok]   Lake: {path}")
    except OSError as exc:
        print(f"[erro] Lake sem permissão de escrita: {exc}")
        ok = False

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
