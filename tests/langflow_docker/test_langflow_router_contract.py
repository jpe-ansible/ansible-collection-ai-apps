from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[2]
COMPOSE = ROOT / "roles/langflow_docker/templates/docker-compose.yml.j2"
TASKS = ROOT / "roles/langflow_docker/tasks/main.yml"


def test_langflow_compose_uses_the_caller_router_inputs():
    compose = COMPOSE.read_text(encoding="utf-8")

    assert 'OPENAI_BASE_URL: "{{ langflow_docker_llm_base_url }}"' in compose
    assert 'OPENAI_API_KEY: "{{ langflow_docker_llm_api_key }}"' in compose
    assert 'OPENAI_COMPATIBLE_BASE_URL: "{{ langflow_docker_llm_base_url }}"' in compose
    assert 'OPENAI_COMPATIBLE_API_KEY: "{{ langflow_docker_llm_api_key }}"' in compose
    assert (
        'LANGFLOW_VARIABLES_TO_GET_FROM_ENVIRONMENT: "OPENAI_BASE_URL,OPENAI_API_KEY,'
        'OPENAI_COMPATIBLE_BASE_URL,OPENAI_COMPATIBLE_API_KEY"'
    ) in compose
    assert 'LANGFLOW_STORE_ENVIRONMENT_VARIABLES: "True"' in compose
    assert 'LANGFLOW_FALLBACK_TO_ENV_VAR: "True"' in compose


def test_router_key_is_required_before_writing_the_compose_file():
    tasks = yaml.safe_load(TASKS.read_text(encoding="utf-8"))
    names = [task["name"] for task in tasks]
    check = names.index("Assert every secret rendered into the LangFlow compose file is present")

    assert check < names.index("Render LangFlow docker-compose.yml")
    assert "langflow_docker_llm_api_key" in tasks[check]["vars"]["openbao_secrets_required_vars"]
