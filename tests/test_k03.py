from pathlib import Path
from src.k03_config_manager import load_config, save_config, get_config_or_default

def test_save_then_load(tmp_path: Path):
    p = tmp_path / "config.json"
    cfg = {"threshold_N": 10, "window_T": 10, "cooldown_C": 60}
    save_config(cfg, str(p))
    assert load_config(str(p)) == cfg

def test_default_when_missing(tmp_path: Path):
    cfg = get_config_or_default(str(tmp_path / "missing.json"))
    assert cfg["threshold_N"] == 10
    assert cfg["group_by"] == "src_ip"