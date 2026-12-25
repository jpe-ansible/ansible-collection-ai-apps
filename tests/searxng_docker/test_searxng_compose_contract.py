from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_compose_renders_upstream_single_container_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_compose_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
            "-e",
            "searxng_docker_secret_key=searxng-test-key searxng_docker_proxy_url=http://192.0.2.10:3128",
        ],
        cwd=REPO_ROOT,
        check=True,
    )


def test_disabled_gate_skips_every_role_task_without_a_secret_key(tmp_path: Path) -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_gate_skip.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
            "-e",
            f"searxng_docker_data_dir={tmp_path / 'searxng'}",
        ],
        cwd=REPO_ROOT,
        check=True,
    )


@pytest.mark.parametrize(
    "given",
    ["searxng_docker_secret_key=test-key", "searxng_docker_proxy_url=http://192.0.2.10:3128"],
)
def test_enabled_role_needs_the_secret_key_and_the_proxy(given: str) -> None:
    result = subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_required_values.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
            "-e",
            given,
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0
    assert "searxng_docker_secret_key and searxng_docker_proxy_url are required." in result.stdout
