# searxng_docker

Runs [SearXNG](https://github.com/searxng/searxng), a metasearch engine, from the upstream image with Docker Compose.
Agents query `/search?q=<query>&format=json`. Every engine request leaves through a forward proxy.

## Usage

```yaml
- hosts: searxng_group
  roles:
    - role: jacobpevans.ai_apps.searxng_docker
      searxng_docker_secret_key: "{{ my_secret_key }}"
      searxng_docker_proxy_url: http://192.0.2.10:3128
```

`jacobpevans.platform.docker_engine` installs Docker first and pulls images through the same proxy.

SearXNG's limiter is off. The play checks `/healthz` after the container has started.

## Variables

| Variable | Default | Meaning |
| --- | --- | --- |
| `searxng_docker_enabled` | `true` | `false` skips every task |
| `searxng_docker_image` | pinned in `defaults/main.yml` | Image with its digest |
| `searxng_docker_container_name` | `searxng` | Name of the container |
| `searxng_docker_restart_policy` | `unless-stopped` | Docker restart policy |
| `searxng_docker_data_dir` | `/opt/searxng` | Folder of the Compose file and `settings.yml` |
| `searxng_docker_port` | `8080` | Port on the host |
| `searxng_docker_memory_limit` | `1g` | Memory limit |
| `searxng_docker_pids_limit` | `256` | Process limit |
| `searxng_docker_uid` | `977` | Owner of `settings.yml` and user of the container |
| `searxng_docker_engines_keep_only` | five engines | Engines to query, each switched on; all others are dropped |
| `searxng_docker_secret_key` | empty | Secret key of the server; required |
| `searxng_docker_proxy_url` | empty | Proxy for engine requests and image pulls; required |
