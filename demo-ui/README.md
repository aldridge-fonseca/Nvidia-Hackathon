# CrisisVision demo UI

Next.js frontend for the CrisisVision prototype. It provides:

- a free-text emergency report form;
- a live analysis page that calls the backend orchestrator;
- scripted false-alarm and real-emergency scenario walkthroughs;
- map visualization for evacuation guidance.

## Prerequisites

- Node.js 20+
- Backend running at `http://localhost:8000` for live analysis

## Setup

```bash
cd demo-ui
npm ci
npm run dev
```

Open <http://localhost:3000>.

## Configuration

The UI calls `http://localhost:8000` by default. To use another backend URL, create `.env.local`:

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Production build

```bash
npm ci
npm run lint
npm run build
npm start
```

## Docker

```bash
docker build -t crisisvision-demo .
docker run -p 3000:3000 crisisvision-demo
```

## Structure

```text
demo-ui/
├── app/
│   ├── analyze/              # Live backend analysis flow
│   ├── components/           # Shared UI components
│   ├── scenario/             # Scripted demo scenarios
│   ├── globals.css
│   ├── layout.tsx
│   └── page.tsx              # Landing page and input form
├── Dockerfile
├── next.config.js
├── package.json
└── tailwind.config.js
```

## Safety note

This is a demonstration interface. It is not an emergency service and must not be used instead of contacting local emergency responders.
