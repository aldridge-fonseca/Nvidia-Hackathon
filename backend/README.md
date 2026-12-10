# CrisisVision backend

FastAPI backend for CrisisVision. It contains one orchestration service and five deterministic mock intelligence services: weather, maps, news, social, and resources.

## Services

| Service | Port | Purpose |
| --- | ---: | --- |
| orchestrator | 8000 | Main API, intelligence aggregation, NVIDIA NIM calls |
| weather | 8001 | Mock weather intelligence |
| maps | 8002 | Mock location and routing data |
| news | 8003 | Mock official/news reports |
| social | 8004 | Mock social-media signals |
| resource | 8005 | Mock emergency resources and shelters |

## Quick start

Prerequisites: Docker, Docker Compose, and an NVIDIA NIM API key for live model calls.

```bash
cd backend
cp .env.example .env
# Edit .env and set NVIDIA_API_KEY
docker compose build
docker compose up -d
```

The orchestrator runs at <http://localhost:8000>. API documentation is at <http://localhost:8000/docs>.

Alternative helper scripts:

```bash
# Linux / macOS
./start.sh
```

```powershell
# Windows
./start.ps1
```

## Key endpoints

- `GET /health` — orchestrator health and configured service URLs
- `POST /test` — gather mock intelligence without calling NVIDIA NIM
- `POST /analyze` — run the two-stage NVIDIA NIM analysis

`POST /analyze` body:

```json
{
  "scenario": "I smell smoke in my house",
  "location": "San Mateo, CA",
  "emergency_type": "fire"
}
```

`emergency_type` must be one of `fire`, `hurricane`, `flood`, or `none`.

## Automated tests

```bash
cd backend
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

## Environment

See [.env.example](.env.example) for all backend options. Important variables:

- `NVIDIA_API_KEY` — required for `POST /analyze`
- `DECISION_MODEL` — defaults to `nvidia/nemotron-mini-4b-instruct`
- `RESPONSE_MODEL` — defaults to `nvidia/nemotron-4-340b-instruct`

## Documentation

- [Implementation details](../docs/backend-implementation.md)
- [Testing guide](../docs/backend-testing.md)
- [Frontend integration](../docs/frontend-integration.md)
- [Prompt reference](../docs/llm-prompts.md)
