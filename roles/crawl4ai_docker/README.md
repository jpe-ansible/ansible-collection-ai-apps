# crawl4ai_docker

Runs [Crawl4AI](https://github.com/unclecode/crawl4ai), a web crawling API, from the upstream image with Docker Compose.
The container is read-only, keeps its working folders in memory and fetches every page through a forward proxy.

```yaml
- hosts: crawl4ai_group
  roles:
    - role: jacobpevans.ai_apps.crawl4ai_docker
```

`jacobpevans.platform.docker_engine` installs Docker first and pulls images through the same proxy.

## Variables

| Variable | Default | Meaning |
| --- | --- | --- |
| `crawl4ai_docker_image` | pinned in `defaults/main.yml` | Image with its digest |
| `crawl4ai_docker_container_name` | `crawl4ai` | Name of the container |
| `crawl4ai_docker_restart_policy` | `unless-stopped` | Docker restart policy |
| `crawl4ai_docker_data_dir` | `/opt/crawl4ai` | Folder of the Compose file |
| `crawl4ai_docker_port` | `11235` | Port on the host |
| `crawl4ai_docker_memory_limit` | `4g` | Memory limit |
| `crawl4ai_docker_pids_limit` | `512` | Process limit |
| `crawl4ai_docker_uid`, `crawl4ai_docker_gid` | `999` | Owner of the in-memory folders |
| `crawl4ai_docker_tmpfs_paths` | six folders | Folders kept in memory |
| `crawl4ai_docker_api_token` | `bao_apps_secrets.crawl4ai_api_token`, else the environment variable `CRAWL4AI_API_TOKEN` | Token callers send; required |
| `crawl4ai_docker_proxy_host` | first `container_ip` in `squid_group` | Address of the proxy |
| `crawl4ai_docker_proxy_port` | `tofu_data.constants.service_ports.squid_proxy` | Port of the proxy |
| `crawl4ai_docker_proxy_url` | from host and port | Proxy for page fetches and image pulls |
