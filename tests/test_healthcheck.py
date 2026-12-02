from pathlib import Path

from scripts.healthcheck import LAYERS, check_lake


def test_check_lake_cria_camadas_e_limpa_probe(tmp_path: Path) -> None:
    paths = check_lake(tmp_path / "lake")

    assert [p.name for p in paths] == list(LAYERS)
    assert all(p.is_dir() for p in paths)
    assert not any((p / ".write_probe").exists() for p in paths)
