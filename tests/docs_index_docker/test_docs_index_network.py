from __future__ import annotations

import subprocess
from pathlib import Path


def test_only_the_tunnel_leads_to_the_internet() -> None:
    subprocess.run(
        ["ansible-playbook", "tests/docs_index_docker/test_docs_index_network.yml", "-i", "localhost,", "-c", "local"],
        cwd=Path(__file__).resolve().parents[2],
        check=True,
    )
