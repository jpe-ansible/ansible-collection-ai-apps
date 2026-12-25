# ansible-collection-ai-apps

Ansible collection for self-hosted AI applications. Galaxy name: `jacobpevans.ai_apps`.

## Roles

| Role | Purpose |
| --- | --- |
| `jacobpevans.ai_apps.crawl4ai_docker` | Crawl4AI web crawling API from the upstream image via Docker Compose, with a forward proxy for all page fetches |
| `jacobpevans.ai_apps.dify_docker` | Self-hosted Dify via Docker Compose: apps, knowledge, agent sandbox and an egress proxy |
| `jacobpevans.ai_apps.docs_index_docker` | Searchable index of product documentation over MCP, one index for each product version |
| `jacobpevans.ai_apps.langgraph_docker` | Self-hosted, zero-cloud LangGraph on an LXC via Docker Compose: the open-source in-memory... |
| `jacobpevans.ai_apps.vpn_exit_docker` | WireGuard tunnel in a container: the only way out for page fetchers |

## Tested with

- `ansible-core` 2.21
- `ansible-core` 2.22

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

To build and install locally:

```bash
ansible-galaxy collection build
ansible-galaxy collection install ./jacobpevans-ai_apps-*.tar.gz
```

## Use

```yaml
- hosts: all
  roles:
    - role: jacobpevans.ai_apps.langgraph_docker
```

## Support and contributing

Report issues on the [GitHub issues page](https://github.com/jpe-ansible/ansible-collection-ai-apps/issues).
This collection follows the [Ansible Code of Conduct](https://docs.ansible.com/ansible/latest/community/code_of_conduct.html).
Releases follow semantic versioning; see [CHANGELOG.md](CHANGELOG.md) for release history.
For contribution guidelines, see the
[Ansible Collections Contributor Guide](https://docs.ansible.com/ansible/latest/community/collection_contributors/index.html).

## Licence

Apache-2.0. See [LICENSE](LICENSE).
