"""Both seed calls run unprivileged on the controller, with the converge writer token."""

from pathlib import Path

import pytest
import yaml

TASKS = Path(__file__).resolve().parents[2] / "roles/dify_docker/tasks"
SEED_ROLE = "dryvist.homelab.openbao_secrets"


def _seed_calls(tasks: list, inherited: dict):
    for task in tasks:
        scope = {**inherited, **{key: task[key] for key in ("delegate_to", "become") if key in task}}
        scope["vars"] = {**inherited.get("vars", {}), **task.get("vars", {})}
        include = task.get("ansible.builtin.include_role", {})
        if include.get("name") == SEED_ROLE and include.get("tasks_from") == "seed_generated":
            yield scope
        yield from _seed_calls(task.get("block", []), scope)


@pytest.mark.parametrize("name", ["storage_and_secret.yml", "seed_agent_leaf.yml"])
def test_seed_calls_use_the_converge_writer_without_become(name: str) -> None:
    text = (TASKS / name).read_text(encoding="utf-8")
    calls = list(_seed_calls(yaml.safe_load(text), {}))

    assert calls
    for call in calls:
        assert call["delegate_to"] == "localhost"
        assert call["become"] is False
        assert call["vars"]["ansible_become"] is False
        assert call["vars"]["openbao_secrets_seed_token"] == "{{ openbao_secrets_converge_writer_token }}"
        assert call["vars"]["openbao_secrets_seed_expected_writer_policy"] == "ansible-converge"
        assert call["vars"]["openbao_secrets_seed_revoke_token"] is False
    assert "BAO_TOKEN" not in text


def test_the_shared_secrets_are_stored_under_the_role_path() -> None:
    defaults = yaml.safe_load((TASKS.parent / "defaults/main/00-stack.yml").read_text(encoding="utf-8"))
    call, = _seed_calls(yaml.safe_load((TASKS / "storage_and_secret.yml").read_text(encoding="utf-8")), {})

    assert defaults["dify_docker_openbao_path"] == "ai/dify"
    assert call["vars"]["openbao_secrets_seed_path"] == "{{ dify_docker_openbao_path }}"
