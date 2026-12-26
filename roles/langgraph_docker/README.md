# langgraph_docker

Deploys a LangGraph server and chat UI from local build contexts with Docker Compose. The server loads a seed graph and keeps its state in memory.

## Requirements

- A Debian target managed by Ansible.
- Nix on the control node to build the prompt catalog used by the seed graph.
- The `community.docker` collection; `jacobpevans.platform.docker_engine` is a role dependency that installs Docker and Compose.

## Main variables

| Variable | Purpose |
| --- | --- |
| `langgraph_docker_data_dir` | Directory that holds the build contexts and Compose project. |
| `langgraph_docker_prompt_file` | Prompt file loaded for the seed graph. |
| `langgraph_docker_assistant_id` | Identifier of the seed graph registered with the server. |
| `langgraph_docker_model` | Model name used by the seed graph. |
| `langgraph_docker_llm_base_url` | Base URL used by the model client. |
| `langgraph_docker_llm_api_key` | Secret credential used by the model client. |
| `langgraph_docker_api_port` | Host port published for the server. |
| `langgraph_docker_chat_ui_port` | Host port published for the chat UI. |
| `langgraph_docker_otel_endpoint` | Base URL used for trace export. |

## Example play

```yaml
- name: Deploy LangGraph
  hosts: application_hosts
  roles:
    - role: jacobpevans.ai_apps.langgraph_docker
```
