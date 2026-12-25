# searxng_docker

Runs [SearXNG](https://github.com/searxng/searxng), a metasearch engine, from the upstream image with Docker Compose.
Agents query `/search?q=<query>&format=json`. Every engine request leaves through a forward proxy.

## Usage

```yaml
- hosts: searxng_group
  roles:
    - role: jacobpevans.ai_apps.searxng_docker
```

`jacobpevans.platform.docker_engine` installs Docker first and pulls images through the same proxy.

SearXNG's limiter is off: it answers 429 to any client whose `Accept` header lacks `text/html`, which is every JSON
client. The play checks `/healthz` after the container has started.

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
| `searxng_docker_uid` | `977` | Owner of `settings.yml`, the user of the image |
| `searxng_docker_engines_keep_only` | six engines | Engines to query; all others are dropped |
| `searxng_docker_secret_key` | `bao_apps_secrets.searxng_secret_key`, else the environment variable `SEARXNG_SECRET_KEY` | Secret key of the server; required |
| `searxng_docker_proxy_host` | first `container_ip` in `squid_group` | Address of the proxy |
| `searxng_docker_proxy_port` | `tofu_data.constants.service_ports.squid_proxy` | Port of the proxy |
| `searxng_docker_proxy_url` | from host and port | Proxy for engine requests and image pulls |
