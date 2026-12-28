from __future__ import annotations

from pathlib import Path

import pytest
import yaml

ROLES = Path(__file__).resolve().parents[1] / "roles"


@pytest.mark.parametrize("role", ["langflow_docker", "sim_docker"])
def test_a_run_keeps_the_database_folder_as_postgresql_set_it(role: str) -> None:
    folder = f"{{{{ {role}_postgres_data_dir }}}}"
    tasks = yaml.safe_load((ROLES / role / "tasks/main.yml").read_text(encoding="utf-8"))
    files = [task for task in tasks if "ansible.builtin.file" in task]
    assert [task["ansible.builtin.file"] for task in files if task["ansible.builtin.file"]["path"] == folder] == [
        {"path": folder, "state": "directory", "mode": "0700"}
    ]
    assert all(folder not in task.get("loop", []) for task in files)
