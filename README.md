# ansible-collection-ai-apps

Ansible collection for self-hosted AI applications. Galaxy name: `jacobpevans.ai_apps`.

## Supported systems

| Role | Purpose | Systems |
| --- | --- | --- |
| [agent_exec](roles/agent_exec/README.md) | Python runtime for CrewAI/LangChain agents with OpenLLMetry tracing (plain LXC) | Debian 12, 13 |
| [crawl4ai_docker](roles/crawl4ai_docker/README.md) | Crawl4AI web crawling API with a forward proxy for all page fetches | Debian 12 |
| [dify_docker](roles/dify_docker/README.md) | Self-hosted Dify: apps, knowledge, agent sandbox and an egress proxy | Debian 12 |
| [docling_serve](roles/docling_serve/README.md) | Converts PDF and office files to Markdown with layout, tables and OCR | Debian 12 |
| [docs_index_docker](roles/docs_index_docker/README.md) | Searchable index of product documentation over MCP | Debian 12 |
| [freellmapi_docker](roles/freellmapi_docker/README.md) | OpenAI-compatible gateway for free LLM API tiers behind a WireGuard sidecar | Debian 12, 13 |
| [langflow_docker](roles/langflow_docker/README.md) | Deploy Langflow with PostgreSQL and Redis through Docker Compose. | Debian 12 |
| [langgraph_docker](roles/langgraph_docker/README.md) | Self-hosted LangGraph with Docker Compose | Debian 12 |
| [llamaindex](roles/llamaindex/README.md) | Embeds document sources into a Qdrant collection on a systemd timer | Debian 12 |
| [next_ai_drawio_docker](roles/next_ai_drawio_docker/README.md) | Next AI Draw.io web UI with an MCP sidecar | Debian 12 |
| [open_webui](roles/open_webui/README.md) | Open WebUI chat front end with caller-configured API, document extraction and telemetry connections | Debian 12 |
| [searxng_docker](roles/searxng_docker/README.md) | SearXNG web search API with a forward proxy for all engine requests | Debian 12 |
| [sim_docker](roles/sim_docker/README.md) | Deploy the Sim application and its supporting services with Docker Compose. | Debian 12 |
| [vpn_exit_docker](roles/vpn_exit_docker/README.md) | WireGuard tunnel in a container: the only way out for page fetchers | Debian 12 |

Systems are those that the role metadata declares or a Molecule scenario runs.

## Install

```yaml
collections:
  - name: https://github.com/jpe-ansible/ansible-collection-ai-apps.git
    type: git
    version: v0
  # Not on Galaxy, so galaxy.yml cannot list them. Install them beside this collection.
  - name: https://github.com/jpe-ansible/ansible-collection-platform.git
    type: git
    version: v0
  - name: https://github.com/jpe-ansible/homelab-contracts.git#/ansible/
    type: git
    version: v5
  # Only `dify_docker` reads it.
  - name: https://github.com/jpe-ansible/ansible-collection-llm-router.git
    type: git
    version: v0
```

## Usage

```yaml
- hosts: all
  roles:
    - role: jacobpevans.ai_apps.langgraph_docker
```

## License

Apache-2.0. See [LICENSE](LICENSE).
