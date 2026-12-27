from __future__ import annotations

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_compose_renders_tunnel_and_provider_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/freellmapi_docker/test_compose_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        check=True,
    )
