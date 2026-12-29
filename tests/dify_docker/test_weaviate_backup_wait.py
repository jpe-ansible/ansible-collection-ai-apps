"""Exercise the live Weaviate backup wait against a local HTTP stand-in."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import subprocess
import threading

import yaml


ROOT = Path(__file__).resolve().parents[2]
TASK_FILE = ROOT / "roles/dify_docker/tasks/upgrade_backup_weaviate.yml"


def _walk(tasks: list[dict]):
    for task in tasks:
        yield task
        for section in ("block", "rescue", "always"):
            yield from _walk(task.get(section, []))


def _wait_block(tasks: list[dict]) -> dict:
    return next(
        task
        for task in tasks
        if any(child.get("register") == "dify_docker_weaviate_backup_status" for child in task.get("block", []))
    )


def test_live_backup_wait_is_bounded_and_reports_an_unfinished_backup(tmp_path: Path):
    tasks = yaml.safe_load(TASK_FILE.read_text(encoding="utf-8"))
    uri_tasks = [task for task in _walk(tasks) if "ansible.builtin.uri" in task]
    total_seconds = 0
    for task in uri_tasks:
        uri = task["ansible.builtin.uri"]
        retries = int(task.get("retries", 0)) if "until" in task else 0
        attempts = retries + 1
        total_seconds += attempts * int(uri.get("timeout", 30)) + retries * int(task.get("delay", 0))
    assert total_seconds < 15 * 60

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            body = b'{"status":"IN_PROGRESS"}'
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        wait = _wait_block(tasks)
        playbook = [
            {
                "hosts": "localhost",
                "gather_facts": False,
                "vars": {
                    "dify_docker_weaviate_backup_module_available": True,
                    "dify_docker_weaviate_backup_api_url": f"http://127.0.0.1:{server.server_port}/backup",
                    "dify_docker_weaviate_backup_id": "test-backup",
                    "dify_docker_weaviate_api_key": "test-token",
                },
                "tasks": [wait],
            }
        ]
        playbook_path = tmp_path / "wait.yml"
        playbook_path.write_text(yaml.safe_dump(playbook), encoding="utf-8")
        local_temp = tmp_path / "ansible-local"
        local_temp.mkdir()
        env = {
            **os.environ,
            "ANSIBLE_LOCAL_TEMP": str(local_temp),
            "ANSIBLE_NOCOLOR": "1",
            "ANSIBLE_HOST_KEY_CHECKING": "False",
        }
        result = subprocess.run(
            ["ansible-playbook", "-i", "localhost,", "-c", "local", str(playbook_path)],
            env=env,
            capture_output=True,
            text=True,
            timeout=120,
            check=False,
        )
    finally:
        server.shutdown()
        thread.join(timeout=5)
        server.server_close()

    output = result.stdout + result.stderr
    assert result.returncode != 0
    assert "Weaviate filesystem backup did not reach a terminal state" in output
