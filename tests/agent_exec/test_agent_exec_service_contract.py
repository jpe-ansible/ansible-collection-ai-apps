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
