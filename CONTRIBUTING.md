# Contributing

Thanks for helping improve CrisisVision.

## Before you start

- Open an issue or discussion before large changes.
- Do not commit API keys, access tokens, `.env` files, or other secrets.
- Do not present generated emergency guidance as validated safety advice.

## Development setup

### Backend

```bash
cd backend
cp .env.example .env
docker compose build
docker compose up -d
```

### Frontend

```bash
cd demo-ui
npm ci
npm run dev
```

## Validation

Before opening a pull request, run:

```bash
cd demo-ui
npm run lint
npm run build

cd ../backend
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements-dev.txt
pytest -q
docker compose build
```

If you change backend Python code, also run a syntax check:

```bash
python3 -m compileall orchestrator services
```

## Pull requests

- Keep changes focused and describe user-visible behavior accurately.
- Update documentation when setup, API shape, or limitations change.
- Include verification commands and results in the pull request description.
- Never commit secrets. If a secret was committed, rotate it before continuing.

## Safety expectations

Changes that affect emergency guidance, prompts, routing, or crisis language should be reviewed carefully. The project is a prototype and should retain clear safety disclaimers.
