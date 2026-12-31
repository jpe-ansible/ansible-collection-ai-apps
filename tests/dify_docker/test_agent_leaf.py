"""The shared read and seed of a Dify leaf in OpenBao."""

from pathlib import Path

from _agent_dsl_shared import _yaml
from _defaults import load_defaults


ROOT = Path(__file__).resolve().parents[2]
READ_TASKS = ROOT / "roles/dify_docker/tasks/read_agent_leaf.yml"
SEED_TASKS = ROOT / "roles/dify_docker/tasks/seed_agent_leaf.yml"


def test_no_task_makes_an_api_key_for_an_app():
    tasks = "".join(path.read_text(encoding="utf-8") for path in (ROOT / "roles/dify_docker/tasks").glob("*.yml"))
    assert "/datasets/api-keys" in tasks
    assert "}}/api-keys" not in tasks


def test_seed_rescue_reads_leaf_before_deleting_created_key():
    seed_block = next(task for task in _yaml(SEED_TASKS) if "block" in task)
    rescue = seed_block["rescue"]

    assert len(rescue) == 3
    readback, delete, fail = rescue
    # The read-back reuses the shared leaf read under the register the rollback reads.
    assert readback["ansible.builtin.include_tasks"] == "read_agent_leaf.yml"
    assert readback["vars"] == {
        "dify_docker_agent_leaf_read_path": "{{ dify_docker_agent_leaf_seed_path }}",
        "dify_docker_agent_leaf_read_register": "dify_docker_agent_leaf_seed_readback",
    }
    assert readback["no_log"] is True
    assert delete["ansible.builtin.uri"]["method"] == "DELETE"
    assert delete["ansible.builtin.uri"]["status_code"] == 204
    assert delete["ansible.builtin.uri"]["headers"] == {
        "Cookie": "{{ dify_docker_console_cookies }}",
        "X-CSRF-Token": "{{ dify_docker_console_csrf_token }}",
    }
    assert delete["ansible.builtin.uri"]["url"] == "{{ dify_docker_agent_leaf_seed_rollback_url }}"
    # The rollback only runs when a caller bound one and the leaf does not
    # hold the value that caller created.
    assert "dify_docker_agent_leaf_seed_rollback_url is defined" in delete["when"]
    assert "dify_docker_agent_leaf_seed_fields[0].name" in delete["when"]
    assert "dify_docker_agent_leaf_seed_fields[0].value" in delete["when"]
    assert delete["no_log"] is True
    assert fail["ansible.builtin.fail"]["msg"] == (
        "The Dify leaf could not be stored in OpenBao."
    )
    assert fail["no_log"] is True


def test_the_agent_apps_path_segment_is_defined_once_and_used_through_its_variable():
    hits = [line.strip() for path in sorted((ROOT / "roles/dify_docker").rglob("*.yml"))
            for line in path.read_text(encoding="utf-8").splitlines() if "agent-apps" in line]
    assert hits == ["dify_docker_agent_app_leaf_segment: agent-apps"]
    assert load_defaults()["dify_docker_agent_app_leaf_segment"] == "agent-apps"


def test_openbao_reads_take_validate_certs_from_a_role_default():
    # Every OpenBao leaf read, the seed read-back included, goes through read_agent_leaf.yml.
    reads = [
        task["community.hashi_vault.vault_kv2_get"]
        for task in _yaml(READ_TASKS)
        if "community.hashi_vault.vault_kv2_get" in task
    ]

    assert len(reads) == 1
    assert {read["validate_certs"] for read in reads} == {"{{ dify_docker_bao_validate_certs }}"}
    assert load_defaults()["dify_docker_bao_validate_certs"] is True
