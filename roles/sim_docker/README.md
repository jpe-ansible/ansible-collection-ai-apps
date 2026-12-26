# sim_docker

Deploys the Sim application with its PostgreSQL and realtime services through
Docker Compose. The role fetches the production Compose file at a pinned commit,
verifies its digest, and pins the service images by digest.

```yaml
- hosts: application_hosts
  roles:
    - role: jacobpevans.ai_apps.sim_docker
```

`jacobpevans.platform.docker_engine` is installed as a role dependency. The
caller supplies the values listed as required in
[`meta/argument_specs.yml`](meta/argument_specs.yml).

## Variables

| Variable | Default or requirement | Meaning |
| --- | --- | --- |
| `sim_docker_release`, `sim_docker_release_commit` | pinned | Upstream release and commit |
| `sim_docker_compose_url`, `sim_docker_compose_sha256` | derived and pinned | Verified production Compose file |
| `sim_docker_compose_file`, `sim_docker_override_file` | upstream and local names | Compose file names |
| `sim_docker_version`, `sim_docker_cron_version` | derived from release and digests | Versions passed to Compose |
| `sim_docker_app_digest`, `sim_docker_realtime_digest`, `sim_docker_migrations_digest`, `sim_docker_cron_digest` | pinned digests | Service image pins |
| `sim_docker_db_image`, `sim_docker_redis_image` | pinned digests | Database and cache images |
| `sim_docker_data_dir` | `/opt/sim` | Persistent data and Compose directory |
| `sim_docker_postgres_data_dir`, `sim_docker_uploads_data_dir` | derived | Persistent service data directories |
| `sim_docker_postgres_internal_data`, `sim_docker_uploads_internal_data` | image paths | Container mount points |
| `sim_docker_app_uid` | `1001` | Owner of the uploads directory |
| `sim_docker_db_name`, `sim_docker_db_user` | `simstudio`, `postgres` | Database and user names |
| `sim_docker_web_port`, `sim_docker_realtime_port` | `3000`, `3002` | Published service ports |
| `sim_docker_public_url` | required | Browser-facing application URL |
| `sim_docker_socket_url` | required | Realtime URL used by browser clients |
| `sim_docker_llm_base_url` | required | Model endpoint base URL |
| `sim_docker_openbao_path` | required | Secret store path for generated values |
| `sim_docker_llm_api_key` | empty | Optional model API key |
