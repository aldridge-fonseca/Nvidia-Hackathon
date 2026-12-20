# Backend implementation

The backend coordinates five mock intelligence services and a two-stage NVIDIA NIM workflow. It is a prototype integration rather than a production emergency-response system.

## Components

- Orchestrator API: `backend/orchestrator/main.py`
- Prompt builders: `backend/orchestrator/prompts.py`
- Emergency-procedure text: `backend/orchestrator/knowledge.py`
- Mock services: `backend/services/{weather,maps,news,social,resource}/server.py`

## Request flow

1. The orchestrator receives `POST /analyze`.
2. It queries the weather, maps, news, social, and resource services in parallel.
3. `DECISION_MODEL` classifies the report as an emergency or false alarm.
4. `RESPONSE_MODEL` generates either a false-alarm assessment or emergency evacuation guidance.
5. The orchestrator merges decision metadata and emergency-procedure text into the response.

Default models:

- `DECISION_MODEL`: `nvidia/nemotron-mini-4b-instruct`
- `RESPONSE_MODEL`: `nvidia/nemotron-4-340b-instruct`

Override them in `backend/.env`.

## API contract

`POST /analyze` accepts:

```json
{
  "scenario": "I smell smoke in my house",
  "location": "San Mateo, CA",
  "emergency_type": "fire"
}
```

Fields:

- `scenario`: free-text report from the user
- `location`: free-text location
- `emergency_type`: one of `fire`, `hurricane`, `flood`, or `none`

The response shape depends on the model output. The frontend expects emergency responses to use keys such as `is_emergency`, `evacuation_steps`, `safe_shelter`, and `emergency_contacts`; false-alarm responses use keys such as `assessment`, `confidence`, `reasoning`, and `suggested_actions`. Because the response is LLM-generated JSON, malformed or incomplete output is still possible.

`POST /test` accepts the same request body and returns the gathered mock intelligence without calling NVIDIA NIM.

## Error handling

- Individual intelligence-service failures are returned as an `error` entry for that service.
- Missing `NVIDIA_API_KEY` returns an HTTP 500 error with a configuration message.
- NVIDIA API HTTP errors are propagated with their upstream status code.
- JSON parse failures in model output return an HTTP 500 error.

## Configuration

See `backend/.env.example` for ports, service URLs, model names, and LLM parameters.

## Running locally

Use Docker Compose directly:

```bash
cd backend
docker compose build
docker compose up -d
```

Or use `start.ps1` on Windows or `start.sh` on Linux/macOS.
