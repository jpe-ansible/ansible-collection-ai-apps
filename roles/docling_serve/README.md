# docling_serve

Runs docling-serve with Docker Compose to convert documents to Markdown, including layout, table structure, and OCR.
The role checks the service health endpoint after deployment.

## Requirements

- A Debian target managed by Ansible.
- The `community.docker` collection and `jacobpevans.platform.docker_engine` role.

## Main variables

| Variable | Purpose |
| --- | --- |
| `docling_serve_port` | Required host and container port. |
| `docling_serve_data_dir` | Directory for the Compose file. |
| `docling_serve_image` | Pinned docling-serve container image. |
| `docling_serve_enable_remote_services` | Allows remote model endpoints. |
| `docling_serve_allow_custom_vlm_config` | Accepts request-supplied vision-language configuration. |
| `docling_serve_enable_ui` | Enables the upstream browser interface. |

See [`meta/argument_specs.yml`](meta/argument_specs.yml) for every option and default.

## Example play

```yaml
- name: Deploy document conversion
  hosts: application_hosts
  roles:
    - role: jacobpevans.ai_apps.docling_serve
      docling_serve_port: 8080
```
