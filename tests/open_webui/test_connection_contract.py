from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROLE_ROOT = REPO_ROOT / "roles" / "open_webui"


def test_connection_inputs_are_declared_and_forwarded() -> None:
    arguments = yaml.safe_load(
        (ROLE_ROOT / "meta" / "argument_specs.yml").read_text(encoding="utf-8")
    )["argument_specs"]["main"]["options"]
    defaults = yaml.safe_load(
        (ROLE_ROOT / "defaults" / "main.yml").read_text(encoding="utf-8")
    )
    files = {
        path.name: path.read_text(encoding="utf-8")
        for path in (ROLE_ROOT / "templates").glob("*.j2")
    }
    files["tasks/main.yml"] = (ROLE_ROOT / "tasks" / "main.yml").read_text(encoding="utf-8")
    files["defaults/main.yml"] = (ROLE_ROOT / "defaults" / "main.yml").read_text(encoding="utf-8")

    forwarded = {
        "open_webui_openai_api_base_url": "open-webui.env.j2",
        "open_webui_openai_api_key": "open-webui.env.j2",
        "open_webui_default_model": "open-webui.env.j2",
        "open_webui_url": "open-webui.env.j2",
        "open_webui_model_group_aliases": "defaults/main.yml",
        "open_webui_capability_members": "defaults/main.yml",
        "open_webui_ocr_model": "defaults/main.yml",
        "open_webui_content_extraction_engine": "open-webui.env.j2",
        "open_webui_docling_server_url": "open-webui.env.j2",
        "open_webui_docling_params": "open-webui.env.j2",
        "open_webui_docling_vlm_model": "defaults/main.yml",
        "open_webui_docling_vlm_config": "defaults/main.yml",
        "open_webui_otel_endpoint": "open-webui.env.j2",
        "open_webui_otel_service_name": "open-webui.env.j2",
        "open_webui_brain_sync_bao_addr": "open-webui-brain-sync.sh.j2",
        "open_webui_brain_sync_bao_mount": "open-webui-brain-sync.sh.j2",
        "open_webui_brain_sync_bao_path": "open-webui-brain-sync.sh.j2",
        "open_webui_brain_sync_bao_field": "open-webui-brain-sync.sh.j2",
        "open_webui_brain_sync_role_id": "open-webui-brain-sync.env.j2",
        "open_webui_brain_sync_secret_id": "open-webui-brain-sync.env.j2",
        "open_webui_brain_sync_interval": "open-webui-brain-sync.timer.j2",
        "open_webui_port": "open-webui.service.j2",
        "open_webui_local_address": "tasks/main.yml",
        "open_webui_hostname": "defaults/main.yml",
        "open_webui_listen_host": "open-webui.service.j2",
    }

    assert set(forwarded) <= set(arguments)
    assert set(defaults) <= set(arguments)
    assert all("type" in option for option in arguments.values())
    for variable, file_name in forwarded.items():
        assert variable in files[file_name]

    for variable in (
        "open_webui_openai_api_base_url",
        "open_webui_openai_api_key",
        "open_webui_hostname",
        "open_webui_listen_host",
        "open_webui_port",
        "open_webui_local_address",
        "open_webui_docling_server_url",
        "open_webui_otel_endpoint",
        "open_webui_secret_key",
        "ai_default_model",
        "llm_router_primary_model",
    ):
        assert arguments[variable]["required"] is True

    role_text = "\n".join(files.values())
    assert "lookup('env'," not in role_text
    assert "PROXMOX_SUBDOMAIN" not in role_text
    assert "ai/public/brain" not in role_text
