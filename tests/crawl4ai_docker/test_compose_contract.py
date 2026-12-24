from __future__ import annotations

import os
import subprocess
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "crawl4ai_docker"


def test_compose_renders_upstream_single_container_contract() -> None:
    subprocess.run(
        [
            "ansible-playbook",
            "tests/crawl4ai_docker/test_compose_contract.yml",
            "-i",
            "localhost,",
            "-c",
            "local",
        ],
        cwd=REPO_ROOT,
        env={**os.environ, "CRAWL4AI_API_TOKEN": "crawl4ai-env-test-token"},
        check=True,
    )


def test_api_token_prefers_bao_and_falls_back_to_the_environment() -> None:
    defaults = yaml.safe_load((ROLE_ROOT / "defaults" / "main.yml").read_text(encoding="utf-8"))
    tasks = yaml.safe_load((ROLE_ROOT / "tasks" / "main.yml").read_text(encoding="utf-8"))
    tasks_text = (ROLE_ROOT / "tasks" / "main.yml").read_text(encoding="utf-8")
    handlers = (ROLE_ROOT / "handlers" / "main.yml").read_text()

    assert defaults["crawl4ai_docker_image"].startswith("unclecode/crawl4ai:")
    assert "@sha256:" in defaults["crawl4ai_docker_image"]
    assert defaults["crawl4ai_docker_port"] == 11235
    assert " ".join(defaults["crawl4ai_docker_api_token"].split()) == (
        "{{ (bao_apps_secrets | default({})).crawl4ai_api_token "
        "| default(lookup('env', 'CRAWL4AI_API_TOKEN'), true) }}"
    )
    assert tasks[0]["ansible.builtin.assert"]["fail_msg"] == (
        "crawl4ai_docker_api_token must be supplied by "
        "bao_apps_secrets.crawl4ai_api_token or CRAWL4AI_API_TOKEN."
    )
    assert 'CRAWL4AI_API_TOKEN: "{{ crawl4ai_docker_api_token }}"' in tasks_text
    assert 'CRAWL4AI_API_TOKEN: "{{ crawl4ai_docker_api_token }}"' in handlers
