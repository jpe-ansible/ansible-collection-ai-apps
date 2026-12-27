from __future__ import annotations

import subprocess
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_compose_renders_web_and_mcp_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/next_ai_drawio_docker/test_compose_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        check=True,
    )
