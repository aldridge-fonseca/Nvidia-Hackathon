# CrisisVision

[![CI](https://github.com/aldridge-fonseca/Nvidia-Hackathon/actions/workflows/ci.yml/badge.svg)](https://github.com/aldridge-fonseca/Nvidia-Hackathon/actions/workflows/ci.yml)

CrisisVision is a prototype emergency-response orchestration system. It combines a Next.js demo interface, a FastAPI orchestrator, five mock intelligence services, and NVIDIA NIM chat models to triage a reported situation and generate either a false-alarm assessment or evacuation guidance.

> **Safety notice:** CrisisVision is a demonstration project, not an emergency service. If you are in danger or need urgent help, contact local emergency services immediately.

![CrisisVision main page](screenshots/01-main-page.png)

## Why this project exists

Emergency information is fragmented across weather, maps, official reports, social signals, and shelter/resource data. CrisisVision explores how a multi-step AI workflow could present that information as a clearer triage and evacuation experience.

The repository was originally built as an NVIDIA hackathon prototype and is now being continued as post-hackathon work. The original submission framing is preserved in [docs/hackathon-submission.md](docs/hackathon-submission.md).

## What it does

- Accepts a free-text emergency report and location in the web UI.
- Queries five local mock intelligence services: weather, maps, news, social, and resources.
- Uses a smaller NVIDIA NIM model for first-pass emergency/false-alarm triage.
- Uses a larger NVIDIA NIM model to generate a detailed assessment or evacuation plan.
- Includes scripted false-alarm and real-emergency walkthroughs with screenshots.

## How it works

![Architecture diagram](screenshots/architecture-diagram.png)

1. The Next.js UI sends the report to the FastAPI orchestrator.
2. The orchestrator queries the weather, maps, news, social, and resource services.
3. A decision model classifies the situation as an emergency or false alarm.
4. A response model generates the final JSON response.
5. The UI renders the assessment or evacuation guidance.

The five intelligence services currently return deterministic mock data. They define the integration shape, but they are not connected to live weather, map, news, social-media, or emergency-resource APIs.

## Quick start

### Prerequisites

- Docker and Docker Compose
- Node.js 20+ for local frontend development
- An NVIDIA NIM API key from [NVIDIA build](https://build.nvidia.com/) for live model calls

### Backend

```bash
cd backend
cp .env.example .env
# Edit .env and set NVIDIA_API_KEY
docker compose build
docker compose up -d
```

The orchestrator runs at <http://localhost:8000>. Interactive API documentation is available at <http://localhost:8000/docs>.

Check the service health:

```bash
curl http://localhost:8000/health
```

Test intelligence gathering without calling NVIDIA NIM:

```bash
curl -X POST http://localhost:8000/test \
  -H "Content-Type: application/json" \
  -d '{"scenario":"Smoke alarm activated","location":"Santa Clara University","emergency_type":"fire"}'
```

### Frontend

```bash
cd demo-ui
npm ci
npm run dev
```

The UI runs at <http://localhost:3000>. By default it calls `http://localhost:8000`; override this with `NEXT_PUBLIC_API_URL` in `demo-ui/.env.local`.

Production build:

```bash
cd demo-ui
npm ci
npm run lint
npm run build
```

Backend smoke tests:

```bash
cd backend
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
```

## Project structure

```text
Nvidia-Hackathon/
├── backend/                  # FastAPI orchestrator and mock intelligence services
│   ├── services/             # Weather, maps, news, social, and resource services
│   └── orchestrator/         # Main API, prompts, and emergency-procedure knowledge
├── demo-ui/                  # Next.js demo interface
├── docs/                     # Hackathon context and technical documentation
├── screenshots/              # UI and architecture screenshots
├── .github/workflows/        # CI
├── LICENSE                   # MIT license
└── README.md
```

## Results and current behavior

The repository contains screenshot walkthroughs of two end-to-end demo paths:

- a smoke-report false alarm with a reassuring assessment and suggested actions;
- a wildfire/structure-fire style emergency with a five-step evacuation route and shelter information.

These walkthroughs demonstrate the intended user experience. They should not be interpreted as validated emergency-response performance, accuracy measurements, or real-world deployment results.

## Limitations

- Intelligence services use mock data rather than live external APIs.
- Generated evacuation guidance has not been validated for real-world use.
- LLM output can be incomplete, incorrect, or invalid JSON.
- There is no authentication, rate limiting, production observability, or hardened deployment configuration.
- The project is a prototype and should not be used to make emergency decisions.

## Documentation

- [Hackathon submission context](docs/hackathon-submission.md)
- [Backend implementation](docs/backend-implementation.md)
- [Backend testing guide](docs/backend-testing.md)
- [Frontend integration](docs/frontend-integration.md)
- [LLM prompt reference](docs/llm-prompts.md)
- [Backend README](backend/README.md)
- [Demo UI README](demo-ui/README.md)

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Security reports are covered in [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE)
