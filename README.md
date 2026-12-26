# ansible-collection-ai-apps

Ansible collection for self-hosted AI applications. Galaxy name: `jacobpevans.ai_apps`.

## Roles

| Role | Purpose |
| --- | --- |
| `jacobpevans.ai_apps.open_webui` | Open WebUI chat front end with caller-configured API, document extraction and telemetry connections |
| `jacobpevans.ai_apps.crawl4ai_docker` | Crawl4AI web crawling API from the upstream image via Docker Compose, with a forward proxy for all page fetches |
| `jacobpevans.ai_apps.dify_docker` | Self-hosted Dify via Docker Compose: apps, knowledge, agent sandbox and an egress proxy |
| `jacobpevans.ai_apps.docs_index_docker` | Searchable index of product documentation over MCP, one index for each product version |
| `jacobpevans.ai_apps.langgraph_docker` | Self-hosted, zero-cloud LangGraph on an LXC via Docker Compose: the open-source in-memory... |
| `jacobpevans.ai_apps.searxng_docker` | SearXNG web search API with JSON results via Docker Compose, with a forward proxy for all engine requests |
| `jacobpevans.ai_apps.vpn_exit_docker` | WireGuard tunnel in a container: the only way out for page fetchers |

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

## Licence

Apache-2.0. See [LICENSE](LICENSE).
