import importlib.util
import sys
from pathlib import Path

from fastapi.testclient import TestClient

BACKEND_DIR = Path(__file__).resolve().parents[1]
ORCHESTRATOR_DIR = BACKEND_DIR / "orchestrator"
sys.path.insert(0, str(ORCHESTRATOR_DIR))

from knowledge import get_procedures  # noqa: E402
from main import app, parse_llm_response  # noqa: E402


def load_service(service_name: str):
    module_path = BACKEND_DIR / "services" / service_name / "server.py"
    spec = importlib.util.spec_from_file_location(f"{service_name}_server", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_parse_llm_response_strips_json_code_fence():
    result = parse_llm_response('```json\n{"is_emergency": false, "confidence": 0.8}\n```')

    assert result == {"is_emergency": False, "confidence": 0.8}


def test_get_procedures_falls_back_to_general_safety():
    procedures = get_procedures("unknown")

    assert "GENERAL EMERGENCY SAFETY" in procedures


def test_weather_fire_fixture_endpoint():
    module = load_service("weather")
    client = TestClient(module.app)

    response = client.get(
        "/weather",
        params={"location": "Santa Clara", "emergency_type": "fire"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["location"] == "Santa Clara"
    assert data["red_flag_warning"] is True


def test_cors_defaults_to_local_frontend_only():
    client = TestClient(app)

    allowed = client.options(
        "/analyze",
        headers={
            "Origin": "http://localhost:3000",
            "Access-Control-Request-Method": "POST",
        },
    )
    rejected = client.options(
        "/analyze",
        headers={
            "Origin": "https://unrelated.example",
            "Access-Control-Request-Method": "POST",
        },
    )

    assert allowed.status_code == 200
    assert allowed.headers["access-control-allow-origin"] == "http://localhost:3000"
    assert rejected.status_code == 400
    assert "access-control-allow-origin" not in rejected.headers
