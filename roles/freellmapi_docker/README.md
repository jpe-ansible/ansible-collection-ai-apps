# freellmapi_docker

Deploys FreeLLMAPI behind a Gluetun WireGuard tunnel with Docker Compose. The role renders the provider allowlist,
creates an encryption key on first run, seeds the client API key, and checks that the kill switch contains egress.

```yaml
- hosts: llm_gateway
  roles:
    - role: jacobpevans.ai_apps.freellmapi_docker
      freellmapi_docker_proton_wg_iface_private_key: "{{ wireguard_private_key }}"
      freellmapi_docker_proton_wg_iface_address: "{{ wireguard_interface_address }}"
      freellmapi_docker_proton_wg_peer_public_key: "{{ wireguard_peer_public_key }}"
      freellmapi_docker_proton_wg_peer_endpoint: "{{ wireguard_peer_endpoint }}"
      freellmapi_docker_api_key: "{{ freellmapi_api_key }}"
```

`jacobpevans.platform.docker_engine` provides Docker and the Compose plugin. The role requires the four WireGuard inputs
and the client API key. The optional `freellmapi_docker_groq_api_key` and `freellmapi_docker_ollama_api_key` default to
empty strings; a provider with an empty key is omitted.

## Variables

| Variable | Default | Meaning |
| --- | --- | --- |
| `freellmapi_docker_gluetun_image` | pinned in `defaults/main.yml` | Tunnel service image and digest |
| `freellmapi_docker_gluetun_container_name` | `gluetun` | Tunnel service container name |
| `freellmapi_docker_image` | pinned in `defaults/main.yml` | FreeLLMAPI image and digest |
| `freellmapi_docker_container_name` | `freellmapi` | API container name |
| `freellmapi_docker_data_dir` | `/opt/freellmapi` | Compose project directory |
| `freellmapi_docker_data_volume_name` | Derived from the data directory | Database volume name |
| `freellmapi_docker_database_path` | `/app/server/data/freeapi.db` | Database path inside the container |
| `freellmapi_docker_seed_marker_path` | Under the data directory | Marker for initial settings seeding |
| `freellmapi_docker_catalog_sync_disabled` | `false` | Catalog sync state in the rendered Compose file |
| `freellmapi_docker_port` | `3001` | Published API port |
| `freellmapi_docker_proton_wg_iface_private_key` | Required | WireGuard interface private key |
| `freellmapi_docker_proton_wg_iface_address` | Required | WireGuard interface address |
| `freellmapi_docker_proton_wg_peer_public_key` | Required | WireGuard peer public key |
| `freellmapi_docker_proton_wg_peer_endpoint` | Required | WireGuard peer IPv4 address and port |
| `freellmapi_docker_groq_api_key` | Empty | Optional provider key |
| `freellmapi_docker_ollama_api_key` | Empty | Optional provider key |
| `freellmapi_docker_api_key` | Required | Client API key seeded into settings |
| `freellmapi_docker_declarative_keyed_providers` | Two keyed providers | Providers whose keys are optional |
| `freellmapi_docker_declarative_anonymous_providers` | Two providers | Providers without API keys |
| `freellmapi_docker_encryption_key_path` | Under the data directory | Persistent encryption key path |
| `freellmapi_docker_killswitch_check` | `true` | Run the tunnel stop and restore check |
| `freellmapi_docker_banned_providers` | Six provider ids | Providers that must remain disabled |
