# agent_exec

The role provisions a Python runtime and systemd service for a user-managed
CrewAI or LangChain entry point. It installs OpenTelemetry instrumentation and
configures large and light model endpoints supplied by the caller.

The light model name is derived from the router model registry. The caller must
provide all three endpoints and an API key:

| Variable | Description |
| --- | --- |
| `agent_exec_otel_endpoint` | OTLP/HTTP base endpoint used for traces. |
| `agent_exec_model_large_base_url` | OpenAI-compatible base URL for the large model tier. |
| `agent_exec_model_light_base_url` | OpenAI-compatible base URL for the light model tier. |
| `agent_exec_api_key` | Required OpenAI-compatible API key for both model tiers. |

Other defaults and role inputs are documented in `meta/argument_specs.yml`.
