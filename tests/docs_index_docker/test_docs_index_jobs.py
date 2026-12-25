from __future__ import annotations

import subprocess
from pathlib import Path


def test_only_missing_and_changing_versions_are_read() -> None:
    subprocess.run(
        ["ansible-playbook", "tests/docs_index_docker/test_docs_index_jobs.yml", "-i", "localhost,", "-c", "local"],
        cwd=Path(__file__).resolve().parents[2],
        check=True,
    )
