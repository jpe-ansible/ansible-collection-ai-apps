from __future__ import annotations

import subprocess
from pathlib import Path

import yaml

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


def test_the_argument_spec_leaves_out_the_derived_model() -> None:
    """Ansible resolves the spec before the role loads the router's registry."""
    spec = yaml.safe_load((REPO_ROOT / "roles/agent_exec/meta/argument_specs.yml").read_text())
    assert "agent_exec_model_light" not in spec["argument_specs"]["main"]["options"]
