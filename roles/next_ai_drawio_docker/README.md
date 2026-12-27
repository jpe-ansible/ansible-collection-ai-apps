# next_ai_drawio_docker

Deploys the Next AI Draw.io web interface and its Streamable HTTP MCP sidecar with Docker Compose. The web interface reads its model menu from the authenticated router catalog.

```yaml
- hosts: drawing_service
  roles:
    - role: jacobpevans.ai_apps.next_ai_drawio_docker
      next_ai_drawio_docker_listen_host: "{{ service_bind_address }}"
      next_ai_drawio_docker_llm_base_url: https://router.example.test/v1
      next_ai_drawio_docker_llm_api_key: "{{ router_api_key }}"
      next_ai_drawio_docker_web_port: 3100
      next_ai_drawio_docker_mcp_port: 3200
```

The role uses `jacobpevans.platform.docker_engine` for Docker setup and `jacobpevans.llm_router.llm_router` for the primary model and allowed MCP tools.

## Variables

| Variable | Default | Meaning |
| --- | --- | --- |
| `next_ai_drawio_docker_web_image` | pinned in `defaults/main.yml` | Web image and digest |
| `next_ai_drawio_docker_mcp_image` | `next-ai-drawio-mcp:4.2.2-0.4.15` | Locally built MCP image tag |
| `next_ai_drawio_docker_mcp_base_image` | pinned in `defaults/main.yml` | MCP image build base and digest |
| `next_ai_drawio_docker_mcp_package` | `@next-ai-drawio/mcp-server@0.4.15` | MCP server package |
| `next_ai_drawio_docker_mcp_bin` | `/opt/next-ai-drawio-mcp/bin/next-ai-drawio-mcp` | MCP executable path |
| `next_ai_drawio_docker_data_dir` | `/opt/next-ai-drawio` | Compose project and data directory |
| `next_ai_drawio_docker_web_service` | `next-ai-drawio` | Web service name |
| `next_ai_drawio_docker_mcp_service` | `next-ai-drawio-mcp` | MCP service name |
| `next_ai_drawio_docker_restart_policy` | `unless-stopped` | Docker restart policy |
| `next_ai_drawio_docker_listen_host` | Required | Host interface for both services |
| `next_ai_drawio_docker_web_internal_port` | `3000` | Web container port |
| `next_ai_drawio_docker_mcp_path` | `/mcp` | MCP HTTP path |
| `next_ai_drawio_docker_default_model` | Router primary model | Default model selected from the router catalog |
| `next_ai_drawio_docker_model_menu` | Default model | Comma-separated model menu; populated from the router catalog |
| `next_ai_drawio_docker_llm_base_url` | Required | OpenAI-compatible router base URL |
| `next_ai_drawio_docker_llm_api_key` | Required | Router key used for catalog access and the web interface |
| `next_ai_drawio_docker_web_port` | Required | Host port for the web interface |
| `next_ai_drawio_docker_mcp_port` | Required | Host port for the MCP sidecar |

The caller supplies all five required values. The router key is not logged.
