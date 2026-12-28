from __future__ import annotations

from pathlib import Path

import pytest
import yaml

ROLES = Path(__file__).resolve().parents[1] / "roles"


@pytest.mark.parametrize("role", ["langflow_docker", "sim_docker"])
def test_a_run_does_not_touch_an_initialized_database_folder(role: str) -> None:
    folder = f"{{{{ {role}_postgres_data_dir }}}}"
    tasks = yaml.safe_load((ROLES / role / "tasks/main.yml").read_text(encoding="utf-8"))
    files = [task for task in tasks if "ansible.builtin.file" in task]
    (create,) = [task for task in files if folder in [task["ansible.builtin.file"]["path"], *task.get("loop", [])]]
    assert create["when"] == f"not {role}_postgres_initialized.stat.exists"
