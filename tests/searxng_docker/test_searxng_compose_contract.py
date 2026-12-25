from __future__ import annotations

import subprocess
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "searxng_docker"
PINNED_IMAGE = (
    "ghcr.io/searxng/searxng:2026.12.12-24d2ed53d"
    "@sha256:2c7656ab9a5f6d50783c9345174d126c070de859ac784045b603b90db7effcd0"
)


def test_compose_renders_upstream_single_container_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_compose_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        check=True,
    )


def test_disabled_gate_skips_every_role_task_without_a_secret_key() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_gate_skip.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        check=True,
    )


def test_enabled_role_fails_without_a_secret_key() -> None:
    result = subprocess.run(
        [
            "ansible-playbook",
            "tests/searxng_docker/test_required_secret.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode != 0, "the enabled role must fail while the secret key is unset"
    assert (
        "searxng_docker_secret_key must be supplied by "
        "bao_apps_secrets.searxng_secret_key." in result.stdout
    )


def test_defaults_and_gate_contract() -> None:
    defaults = yaml.safe_load((ROLE_ROOT / "defaults" / "main.yml").read_text(encoding="utf-8"))
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "main.yml").read_text(encoding="utf-8"))

    assert defaults["searxng_docker_image"] == PINNED_IMAGE
    assert defaults["searxng_docker_port"] == 8080
    assert defaults["searxng_docker_enabled"] is True
    assert defaults["searxng_docker_engines_keep_only"] == [
        "duckduckgo",
        "brave",
        "wikipedia",
        "github",
        "stackoverflow",
        "arxiv",
    ]
    assert all(
        "searxng_docker_enabled | bool" in task["when"] for task in tasks
    )
