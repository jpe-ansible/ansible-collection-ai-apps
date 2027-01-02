from __future__ import annotations

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_service_and_tracing_endpoint_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/agent_exec/test_service_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        check=True,
    )


def test_the_argument_spec_names_no_value_of_the_router_role() -> None:
    """Ansible resolves the spec before the role loads the router's registry."""
    spec = REPO_ROOT / "roles/agent_exec/meta/argument_specs.yml"
    assert "llm_router" not in spec.read_text()
