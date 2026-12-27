# langflow_docker

Deploys Langflow, PostgreSQL, and Redis with Docker Compose. The role pins its
container images by digest and stores generated application secrets through the
shared OpenBao role.

```yaml
- hosts: application_hosts
  roles:
    - role: jacobpevans.ai_apps.langflow_docker
```

`jacobpevans.platform.docker_engine` is installed as a role dependency. The
caller supplies the values listed as required in
[`meta/argument_specs.yml`](meta/argument_specs.yml).

## Variables

| Variable | Default or requirement | Meaning |
| --- | --- | --- |
| `langflow_docker_app_image`, `langflow_docker_postgres_image`, `langflow_docker_redis_image` | pinned digests | Container images |
| `langflow_docker_container_name` | `langflow` | Container name |
| `langflow_docker_data_dir` | `/opt/langflow` | Persistent data and Compose directory |
| `langflow_docker_postgres_data_dir`, `langflow_docker_app_data_dir` | derived | Persistent service data directories |
| `langflow_docker_postgres_internal_data`, `langflow_docker_app_internal_data` | image paths | Container mount points |
| `langflow_docker_db_service`, `langflow_docker_app_service`, `langflow_docker_redis_service` | service names | Compose service names |
| `langflow_docker_db_name`, `langflow_docker_db_user` | `langflow` | PostgreSQL database and user |
| `langflow_docker_restart_policy` | `unless-stopped` | Docker restart policy |
| `langflow_docker_database_url` | derived | PostgreSQL URL from the role settings |
| `langflow_docker_superuser`, `langflow_docker_superuser_password` | empty | Optional; generated and kept in the secret store when empty |
| `langflow_docker_db_password`, `langflow_docker_secret_key` | empty | Optional; generated and kept in the secret store when empty |
| `langflow_docker_llm_api_key` | empty | Optional model API key |
| `langflow_docker_web_port` | required | Published web service port |
| `langflow_docker_postgres_port` | required | PostgreSQL service port |
| `langflow_docker_redis_port` | required | Redis service port |
| `langflow_docker_llm_base_url` | required | Model endpoint base URL |
| `langflow_docker_openbao_path` | required | Secret store path for generated values |
