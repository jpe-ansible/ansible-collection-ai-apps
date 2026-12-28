from __future__ import annotations

from pathlib import Path

import pytest
import yaml

ROLES = Path(__file__).resolve().parents[1] / "roles"


@pytest.mark.parametrize("role", ["langflow_docker", "sim_docker"])
def test_images_are_pulled_in_their_own_step_before_the_deploy(role: str) -> None:
    tasks = yaml.safe_load((ROLES / role / "tasks/main.yml").read_text(encoding="utf-8"))
    pull = next(i for i, task in enumerate(tasks) if "community.docker.docker_compose_v2_pull" in task)
    options = dict(tasks[pull]["community.docker.docker_compose_v2_pull"])
    assert options.pop("policy") == "missing"
    deploy = dict(tasks[pull + 1]["community.docker.docker_compose_v2"])
    assert deploy.pop("state") == "present"
    assert options == deploy
