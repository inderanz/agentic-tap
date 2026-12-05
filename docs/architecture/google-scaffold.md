# Google ADK scaffold provenance

CLI version: 1.6.1

Source: [Google Agents CLI](https://github.com/google/agents-cli), [project structure](https://google.github.io/agents-cli/guide/project-structure/).

Imported from a separately generated, reviewed Python prototype. The default agent, tools and generated tests are samples, not ATAP functionality or evidence of bank controls. Do not run live inference, generated integration/evaluation tests, build/deploy or infrastructure commands until separately approved. Original ATAP AGENTS.md remains authoritative; review Google guidance for applicable patterns. Default model, telemetry, SDK dependencies and environment must be qualified. The native-first architecture and independent verifier boundaries remain unchanged.

Imported files:
- `Dockerfile`
- `agents-cli-manifest.yaml`
- `app/__init__.py`
- `app/agent.py`
- `app/app_utils/a2a.py`
- `app/app_utils/reasoning_engine_adapter.py`
- `app/app_utils/services.py`
- `app/fast_api_app.py`
- `pyproject.toml`
- `tests/eval/datasets/README.md`
- `tests/eval/datasets/basic-dataset.json`
- `tests/eval/eval_config.yaml`
- `tests/eval/response_quality.py`
- `tests/integration/test_agent.py`
- `tests/integration/test_server_e2e.py`
- `tests/unit/test_dummy.py`
- `uv.lock`
