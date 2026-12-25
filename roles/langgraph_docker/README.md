# langgraph_docker

Builds and runs an in-memory LangGraph server (`langgraph dev`) and an Agent Chat UI container via Docker Compose.
No cloud services are required; runs use an OpenAI-compatible model endpoint and export traces over OTLP/HTTP.

## Requirements

- Debian Bookworm target with Docker Engine and Compose plugin (provided by `jacobpevans.platform.docker_engine`).
- `nix` on the controller to build the prompt catalog flake.
- `PROXMOX_SUBDOMAIN` set in the environment.
- Inventory values for `tofu_data` service ports (`langgraph_api`, `agent_chat_ui_web`),
  `ai_orchestration_ollama_base_url`, `ai_orchestration_otel_endpoint`, and
  `bao_apps_secrets.langgraph_llm_router_key`.

## Usage

```yaml
- hosts: all
  roles:
    - role: jacobpevans.ai_apps.langgraph_docker
```

All variables and defaults are documented in [`meta/argument_specs.yml`](meta/argument_specs.yml).
