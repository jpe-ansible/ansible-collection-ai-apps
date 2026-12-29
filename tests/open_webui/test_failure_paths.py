"""Run the brain-sync script with local stand-ins."""

from pathlib import Path
import json
import os
import shlex
import subprocess

from jinja2 import Environment, StrictUndefined

ROOT = Path(__file__).resolve().parents[2]
ROLE = ROOT / "roles/open_webui"
SCRIPT_TEMPLATE = ROLE / "templates/open-webui-brain-sync.sh.j2"


def _write_executable(path: Path, contents: str) -> None:
    path.write_text(contents, encoding="utf-8")
    path.chmod(0o755)


def _brain_sync_workspace(tmp_path: Path) -> tuple[Path, Path, Path, dict[str, str]]:
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    env_file = tmp_path / "open-webui.env"
    env_file.write_text("OPENAI_API_KEY=router-private-token\nDEFAULT_MODELS=old-model\n", encoding="utf-8")
    state_dir = tmp_path / "state"
    state_file = state_dir / "current-model"
    state_dir.mkdir()
    state_file.write_text("old-model\n", encoding="utf-8")
    audit_file = tmp_path / "curl-argv-audit"

    template = Environment(undefined=StrictUndefined, keep_trailing_newline=True)
    template.filters["to_json"] = json.dumps
    template.filters["quote"] = shlex.quote
    rendered = template.from_string(SCRIPT_TEMPLATE.read_text(encoding="utf-8")).render(
        ansible_managed="local test",
        open_webui_brain_sync_interval="5min",
        open_webui_brain_sync_bao_addr="http://bao.test",
        open_webui_brain_sync_bao_mount="secret",
        open_webui_brain_sync_bao_path="brain",
        open_webui_brain_sync_bao_field="model",
        open_webui_openai_api_base_url="http://router.test/v1",
        open_webui_brain_sync_state_file=str(state_file),
        open_webui_default_model="old-model",
        open_webui_model_name_map={},
        open_webui_brain_sync_state_dir=str(state_dir),
        open_webui_user="open-webui",
    )
    rendered = rendered.replace('ENV_FILE="/etc/open-webui.env"', f'ENV_FILE="{env_file}"')
    script_path = tmp_path / "open-webui-brain-sync.sh"
    script_path.write_text(rendered, encoding="utf-8")
    script_path.chmod(0o755)

    _write_executable(bin_dir / "bao-approle", "#!/bin/bash\nprintf '%s\\n' 'vault-private-token'\n")
    _write_executable(
        bin_dir / "curl",
        """#!/bin/bash
unsafe=0
for arg in "$@"; do
  case "$arg" in
    *vault-private-token*|*router-private-token*) unsafe=1 ;;
  esac
done
if [[ "$unsafe" == 1 ]]; then printf 'unsafe\\n' >> "$CURL_ARGV_AUDIT"; else printf 'safe\\n' >> "$CURL_ARGV_AUDIT"; fi
printf '{}'
""",
    )
    _write_executable(
        bin_dir / "jq",
        """#!/bin/bash
case " $* " in
  *" --arg m "*) printf 'true\\n' ;;
  *) printf 'new-model\\n' ;;
esac
""",
    )
    _write_executable(
        bin_dir / "systemctl",
        """#!/bin/bash
case " $* " in
  *" restart open-webui "*)
    if [[ "$FAIL_RESTART" == 1 ]]; then exit 42; fi
    ;;
esac
exit 0
""",
    )
    _write_executable(bin_dir / "logger", "#!/bin/bash\nexit 0\n")
    _write_executable(bin_dir / "chown", "#!/bin/bash\nexit 0\n")
    _write_executable(
        bin_dir / "sed",
        """#!/usr/bin/env python3
import sys

path = sys.argv[-1]
replacement = sys.argv[-2].split("|")[2].split("=", 1)[1]
lines = open(path, encoding="utf-8").read().splitlines()
with open(path, "w", encoding="utf-8") as output:
    for line in lines:
        output.write(("DEFAULT_MODELS=" + replacement if line.startswith("DEFAULT_MODELS=") else line) + "\\n")
""",
    )

    env = {
        **os.environ,
        "PATH": f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}",
        "OPENBAO_ROLE_ID": "test-role-id",
        "OPENBAO_SECRET_ID": "test-secret-id",
        "CURL_ARGV_AUDIT": str(audit_file),
        "FAIL_RESTART": "0",
    }
    return script_path, env_file, state_file, env


def _run_brain_sync(script: Path, env: dict[str, str], fail_restart: bool = False):
    return subprocess.run(
        ["/bin/bash", str(script)],
        env={**env, "FAIL_RESTART": "1" if fail_restart else "0"},
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )


def test_brain_sync_state_advances_only_after_restart_succeeds(tmp_path: Path):
    script, env_file, state_file, env = _brain_sync_workspace(tmp_path)

    failed_restart = _run_brain_sync(script, env, fail_restart=True)
    assert failed_restart.returncode == 42
    assert state_file.read_text(encoding="utf-8") == "old-model\n"
    assert "DEFAULT_MODELS=new-model" in env_file.read_text(encoding="utf-8")

    successful_restart = _run_brain_sync(script, env)
    assert successful_restart.returncode == 0
    assert state_file.read_text(encoding="utf-8") == "new-model\n"


def test_brain_sync_token_headers_stay_out_of_curl_arguments(tmp_path: Path):
    script, _env_file, _state_file, env = _brain_sync_workspace(tmp_path)

    result = _run_brain_sync(script, env)

    assert result.returncode == 0
    assert (tmp_path / "curl-argv-audit").read_text(encoding="utf-8").splitlines() == ["safe", "safe"]
