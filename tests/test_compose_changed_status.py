from __future__ import annotations

from pathlib import Path

import jinja2
import pytest
import yaml

ROLES_ROOT = Path(__file__).resolve().parents[1] / "roles"


def _compose_tasks_with_own_changed_when() -> list:
    params = []
    for path in sorted(ROLES_ROOT.glob("*/tasks/*.yml")):
        for task in yaml.safe_load(path.read_text(encoding="utf-8")) or []:
            if "community.docker.docker_compose_v2" in task and ".actions" in str(task.get("changed_when")):
                params.append(pytest.param(task, id=path.relative_to(ROLES_ROOT).parts[0]))
    return params


@pytest.mark.parametrize("task", _compose_tasks_with_own_changed_when())
@pytest.mark.parametrize(("status", "changed"), [("Recreate", True), ("Starting", False)])
def test_recreated_container_reports_changed(task: dict, status: str, changed: bool) -> None:
    expression = jinja2.Environment().compile_expression(task["changed_when"])
    assert expression(**{task["register"]: {"actions": [{"status": status}]}}) is changed
