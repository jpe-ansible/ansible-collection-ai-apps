from __future__ import annotations

import re
from pathlib import Path

import jinja2
import pytest
import yaml
from jinja2 import meta
from jinja2.nativetypes import NativeEnvironment

ROOT = Path(__file__).resolve().parents[2]
ROLE = ROOT / "roles/sim_docker"
DEFAULTS = yaml.safe_load((ROLE / "defaults/main.yml").read_text(encoding="utf-8"))
TASKS = yaml.safe_load((ROLE / "tasks/main.yml").read_text(encoding="utf-8"))
OVERRIDE_TEMPLATE = (ROLE / "templates/docker-compose.override.yml.j2").read_text(encoding="utf-8")
ENV_TEMPLATE = (ROLE / "templates/env.j2").read_text(encoding="utf-8")
SEED_TASK = "Seed the Sim secrets through the shared seed_generated task"
SEED_FIELDS = {
    "POSTGRES_PASSWORD",
    "BETTER_AUTH_SECRET",
    "ENCRYPTION_KEY",
    "INTERNAL_API_SECRET",
    "API_ENCRYPTION_KEY",
    "CRON_SECRET",
}
SHA256_HEX = re.compile(r"^[0-9a-f]{64}$")
DIGEST_REF = re.compile(r"^[a-z0-9./-]+:[$A-Za-z0-9._{}-]+@sha256:[0-9a-f]{64}$")
FULL_COMMIT = re.compile(r"^[0-9a-f]{40}$")
VERSION = re.compile(r"^v\d+\.\d+\.\d+$")
ROLE_INPUTS = {
    "sim_docker_public_url": "https://sim.example.test",
    "sim_docker_socket_url": "wss://socket.example.test",
    "sim_docker_openbao_path": "example.test/sim",
    "sim_docker_llm_base_url": "https://llm.example.test/v1",
}
RUNTIME_VALUES = {
    "sim_docker_db_password": "fixture-db-password",
    "sim_docker_better_auth_secret": "fixture-better-auth-secret",
    "sim_docker_encryption_key": "fixture-encryption-key",
    "sim_docker_internal_api_secret": "fixture-internal-api-secret",
    "sim_docker_api_encryption_key": "fixture-api-encryption-key",
    "sim_docker_cron_secret": "fixture-cron-secret",
    "sim_docker_llm_api_key": "",
}


def _context(**overrides: str) -> dict:
    context = {key: value for key, value in DEFAULTS.items() if "lookup(" not in str(value)}
    context.update(ROLE_INPUTS)
    context.update(RUNTIME_VALUES)
    context.update(overrides)
    env = jinja2.Environment(undefined=jinja2.StrictUndefined)
    for dummy in range(4):
        for key, value in list(context.items()):
            if key not in RUNTIME_VALUES and isinstance(value, str) and "{{" in value:
                context[key] = env.from_string(value).render(**context)
    return context


def _render(source: str, **overrides: str) -> str:
    return jinja2.Environment(undefined=jinja2.StrictUndefined, autoescape=False).from_string(source).render(**_context(**overrides))


def _override(**overrides: str) -> dict:
    return yaml.safe_load(_render(OVERRIDE_TEMPLATE, **overrides))


def _env(**overrides: str) -> dict:
    return {
        name: value
        for line in _render(ENV_TEMPLATE, **overrides).splitlines()
        if line and not line.startswith("#") and "=" in line
        for name, value in [line.split("=", 1)]
    }


def _task(name: str) -> dict:
    return next(task for task in TASKS if task.get("name") == name)


def test_vendor_compose_is_pinned_by_commit_and_checksum() -> None:
    assert FULL_COMMIT.fullmatch(DEFAULTS["sim_docker_release_commit"])
    assert SHA256_HEX.fullmatch(DEFAULTS["sim_docker_compose_sha256"])
    assert _context()["sim_docker_compose_url"].endswith(
        f"/{DEFAULTS['sim_docker_release_commit']}/docker-compose.prod.yml"
    )

    fetch = _task("Fetch Sim's vendor production compose file at the pinned release commit")
    assert fetch["ansible.builtin.get_url"]["checksum"] == "sha256:{{ sim_docker_compose_sha256 }}"
    assert fetch["ansible.builtin.get_url"]["url"] == "{{ sim_docker_compose_url }}"
    assert not (ROLE / "templates/docker-compose.yml.j2").exists()


def test_seed_reads_caller_openbao_path() -> None:
    assert _task(SEED_TASK)["block"][0]["vars"]["openbao_secrets_seed_path"] == "{{ sim_docker_openbao_path }}"


def test_override_publishes_no_database_port() -> None:
    services = _override()["services"]

    assert "ports" not in services["db"]
    assert all("ports" not in service for service in services.values())
    assert "5432" not in OVERRIDE_TEMPLATE


def test_override_mounts_uploads_and_bind_mounts_the_database() -> None:
    context = _context()
    services = _override()["services"]

    assert f"{context['sim_docker_uploads_data_dir']}:/app/uploads" in services["simstudio"]["volumes"]
    assert f"{context['sim_docker_postgres_data_dir']}:/var/lib/postgresql/data" in services["db"]["volumes"]


def test_uploads_directory_is_owned_by_the_app_user() -> None:
    upload_task = _task("Create the Sim uploads directory owned by the app user")

    assert upload_task["ansible.builtin.file"]["owner"] == "{{ sim_docker_app_uid }}"


def test_every_image_is_digest_pinned_and_sim_images_follow_sim_version() -> None:
    services = _override()["services"]

    for name, service in services.items():
        assert DIGEST_REF.fullmatch(service["image"]), name
    for name in ("simstudio", "realtime", "migrations"):
        assert "${SIM_VERSION}@sha256:" in services[name]["image"], name

    context = _context()
    digest_names = (
        "sim_docker_app_digest",
        "sim_docker_realtime_digest",
        "sim_docker_migrations_digest",
        "sim_docker_cron_digest",
    )
    for name in digest_names:
        assert SHA256_HEX.fullmatch(context[name].removeprefix("sha256:")), name
    for name in digest_names[:3]:
        assert f"{{{{ {name} }}}}" in OVERRIDE_TEMPLATE
    assert "{{ sim_docker_cron_digest }}" in DEFAULTS["sim_docker_cron_version"]
    assert "SIM_CRON_VERSION={{ sim_docker_cron_version }}" in ENV_TEMPLATE


def test_env_pins_sim_version_and_cron() -> None:
    context = _context()
    env = _env()

    assert VERSION.fullmatch(context["sim_docker_version"])
    assert env["SIM_VERSION"] == context["sim_docker_version"]
    assert env["SIM_CRON_VERSION"] == context["sim_docker_cron_version"]
    assert env["SIM_CRON_VERSION"].startswith(f"{context['sim_docker_release']}@sha256:")
    assert "SIM_VERSION={{ sim_docker_version }}" in ENV_TEMPLATE


def test_env_turns_off_hosted_features() -> None:
    env = _env()

    assert env["NEXT_PUBLIC_CHAT_DISABLED"] == "true"
    assert env["NEXT_TELEMETRY_DISABLED"] == "1"
    for name in (
        "COPILOT_API_KEY",
        "SIM_AGENT_API_URL",
        "MSHIP_SYSPROMPT_OVERRIDE",
        "BILLING_ENABLED",
        "OLLAMA_URL",
    ):
        assert name not in env, name


@pytest.mark.parametrize(
    ("llm_base_url", "configured"),
    [
        pytest.param("", False, id="not-configured"),
        pytest.param("https://llm.example.test/v1", True, id="configured"),
    ],
)
def test_llm_endpoint_renders_only_when_configured(llm_base_url: str, configured: bool) -> None:
    env = _env(sim_docker_llm_base_url=llm_base_url)

    assert ("VLLM_BASE_URL" in env) is configured
    if configured:
        assert env["VLLM_BASE_URL"] == llm_base_url
        assert "VLLM_API_KEY" in env


def test_seed_binds_the_converge_writer_policy() -> None:
    assert _task(SEED_TASK)["block"][0]["vars"]["openbao_secrets_seed_expected_writer_policy"] == "ansible-converge"


def test_seed_covers_every_secret_the_env_file_writes() -> None:
    fields = _task(SEED_TASK)["block"][0]["vars"]["openbao_secrets_seed_fields"]
    env_names = set(_env())

    assert {field["name"] for field in fields} == SEED_FIELDS
    assert SEED_FIELDS <= env_names


@pytest.mark.parametrize(
    ("postgres_initialized", "generation_allowed"),
    [
        pytest.param(True, False, id="initialized-database"),
        pytest.param(False, True, id="new-database"),
    ],
)
def test_secrets_are_generated_only_before_postgres_initializes(
    postgres_initialized: bool, generation_allowed: bool
) -> None:
    fields = _task(SEED_TASK)["block"][0]["vars"]["openbao_secrets_seed_fields"]
    context = {"sim_docker_postgres_initialized": {"stat": {"exists": postgres_initialized}}}

    for field in fields:
        rendered = NativeEnvironment().from_string(field["generate"]).render(**context)
        assert rendered is generation_allowed, field["name"]


@pytest.mark.parametrize("template", [OVERRIDE_TEMPLATE, ENV_TEMPLATE], ids=["override", "env"])
def test_every_template_variable_is_defined_by_the_role(template: str) -> None:
    names = meta.find_undeclared_variables(jinja2.Environment().parse(template))

    assert names <= set(_context())
