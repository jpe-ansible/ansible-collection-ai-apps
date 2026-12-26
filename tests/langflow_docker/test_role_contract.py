from __future__ import annotations

from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "langflow_docker"


def test_caller_inputs_are_required_and_every_default_has_an_argument_spec() -> None:
    defaults_path = ROLE_ROOT / "defaults" / "main.yml"
    defaults_text = defaults_path.read_text(encoding="utf-8")
    defaults = yaml.safe_load(defaults_text)
    specs = yaml.safe_load((ROLE_ROOT / "meta" / "argument_specs.yml").read_text(encoding="utf-8"))
    options = specs["argument_specs"]["main"]["options"]

    required = {
        "langflow_docker_web_port",
        "langflow_docker_postgres_port",
        "langflow_docker_redis_port",
        "langflow_docker_llm_base_url",
        "langflow_docker_openbao_path",
    }
    assert set(options) == set(defaults) | required
    assert all(name not in defaults and options[name]["required"] for name in required)
    assert "lookup(" not in defaults_text
    assert "hostvars[" not in defaults_text
