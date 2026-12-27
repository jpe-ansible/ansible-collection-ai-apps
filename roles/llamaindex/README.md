# llamaindex

Deploys a LlamaIndex document indexer. A systemd timer fetches configured sources, embeds their content through an
OpenAI-compatible endpoint, and builds a Qdrant collection. An optional timer indexes agent-session events from a
search endpoint.

## Requirements

- A Debian target managed by Ansible.
- A Qdrant service and an OpenAI-compatible embedding endpoint.
- Caller-supplied source definitions and credentials.

## Required variables

| Variable | Purpose |
| --- | --- |
| `llamaindex_qdrant_host` | Qdrant host name or address. |
| `llamaindex_qdrant_port` | Qdrant HTTP port. |
| `llamaindex_qdrant_api_key` | Qdrant API key. |
| `llamaindex_qdrant_collection` | Collection used for document vectors. |
| `llamaindex_router_base_url` | Embedding endpoint base URL. |
| `llamaindex_router_api_key` | Embedding endpoint API key. |
| `llamaindex_sources` | One or more URL or local-file sources. |

To render the optional registry document, set `llamaindex_registry_enabled: true` and provide `llamaindex_registry`.
To enable agent-session indexing, set `llamaindex_agent_sessions_enabled: true` and provide
`llamaindex_splunk_url` and `llamaindex_splunk_search_token`. Log forwarding also requires
`llamaindex_syslog_host` and `llamaindex_syslog_port` when `llamaindex_syslog_route_enabled` is true.

See [`meta/argument_specs.yml`](meta/argument_specs.yml) for every option and default.

## Example play

```yaml
- name: Deploy a document index
  hosts: application_hosts
  roles:
    - role: jacobpevans.ai_apps.llamaindex
      llamaindex_qdrant_host: qdrant.example.test
      llamaindex_qdrant_port: 6333
      llamaindex_qdrant_api_key: "{{ qdrant_api_key }}"
      llamaindex_router_base_url: https://embeddings.example.test/v1
      llamaindex_router_api_key: "{{ embedding_api_key }}"
      llamaindex_sources:
        - name: product-docs
          url: https://docs.example.com/llms-full.txt
          required: true
```
