# open_webui

Installs Open WebUI in a Python virtual environment and runs it as a systemd
service. It configures an OpenAI-compatible API, document extraction, OTLP
telemetry, secure browser settings and an optional timer that updates the
default model from OpenBao.

```yaml
- hosts: open_webui_hosts
  roles:
    - role: jacobpevans.ai_apps.open_webui
```

The caller supplies each endpoint and credential. The role does not look them
up from the environment or infer a service address.

## Connection variables

| Variable | Required | Purpose |
| --- | --- | --- |
| `open_webui_openai_api_base_url` | Yes | OpenAI-compatible API base used by chat and document extraction |
| `open_webui_openai_api_key` | Yes | Credential for the API |
| `open_webui_hostname` | Yes | Public name used to derive the HTTPS URL for links, CORS and cookies |
| `open_webui_listen_host` | Yes | Address on which the service listens |
| `open_webui_port` | Yes | Port used by the service and local health checks |
| `open_webui_local_address` | Yes | Address used by health and onboarding requests |
| `open_webui_docling_server_url` | Yes | Document extraction service URL |
| `open_webui_otel_endpoint` | Yes | OTLP/HTTP receiver for traces and metrics |
| `open_webui_secret_key` | Yes | Stable key for session and data encryption; at least 32 characters |
| `ai_default_model` | Yes | Default chat model selected by the caller |
| `llm_router_primary_model` | Yes | Primary model supplied by the caller's model registry |

The caller may also provide `open_webui_model_group_aliases`,
`open_webui_capability_members` and `open_webui_ocr_model`. When omitted, the
role reads the corresponding values from the shared model registry. It derives
`open_webui_model_name_map`, `open_webui_default_model` and the document
extraction model from those values.

## Optional model sync

`open_webui_brain_sync_enabled` defaults to `true`. When the role ID and secret
ID are empty, the timer stays idle. To enable live model updates, provide
`open_webui_brain_sync_bao_addr`, `open_webui_brain_sync_bao_path`,
`open_webui_brain_sync_role_id` and `open_webui_brain_sync_secret_id`. The
caller may change `open_webui_brain_sync_bao_mount` (default `secret`) and
`open_webui_brain_sync_bao_field` (default `active_model`). The timer updates
the service only when the candidate model differs from the current model and
the configured API confirms that the model has a context window.

The role calls `dryvist.homelab.bao_approle_cli` by its full collection name to
install the CLI used by the timer.

## Other settings

| Variable | Default | Purpose |
| --- | --- | --- |
| `open_webui_user` | `open-webui` | Service account |
| `open_webui_home` | `/opt/open-webui` | Service account home and working directory |
| `open_webui_venv` | `/opt/open-webui/venv` | Python virtual environment |
| `open_webui_data_dir` | `/var/lib/open-webui` | Persistent application data |
| `open_webui_python` | `3.11` | Python version |
| `open_webui_uv_install_url` | Upstream uv installer | Installer URL |
| `open_webui_content_extraction_engine` | `docling` | Extraction engine |
| `open_webui_docling_vlm_prompt` | `document parsing.` | Prompt for page extraction |
| `open_webui_otel_service_name` | `open-webui` | Telemetry service name |
| `open_webui_admin_email` | Empty | First administrator email, required only before onboarding |
| `open_webui_admin_password` | Empty | First administrator password, required only before onboarding |
| `open_webui_brain_sync_interval` | `5min` | Model sync timer interval |

See `meta/argument_specs.yml` for all settings, including the document
extraction parameters and model sync file paths.
