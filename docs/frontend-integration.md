# Frontend integration

The Next.js UI calls the backend orchestrator through `POST /analyze`.

## Base URL

Set the API base URL in `demo-ui/.env.local`:

```bash
NEXT_PUBLIC_API_URL=http://localhost:8000
```

If it is not set, the UI defaults to `http://localhost:8000`.

## Request

`POST ${NEXT_PUBLIC_API_URL}/analyze`

Headers:

```text
Content-Type: application/json
```

Body:

```json
{
  "scenario": "I smell smoke in my dorm",
  "location": "San Jose, CA",
  "emergency_type": "fire"
}
```

`emergency_type` must be one of `fire`, `hurricane`, `flood`, or `none`.

## Example

```ts
const apiBase = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export async function analyze(payload: {
  scenario: string;
  location: string;
  emergency_type: 'fire' | 'hurricane' | 'flood' | 'none';
}) {
  const response = await fetch(`${apiBase}/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  });

  if (!response.ok) {
    throw new Error(`Analyze failed: ${response.status}`);
  }

  return response.json();
}
```

## CORS

The orchestrator allows `http://localhost:3000` and `http://127.0.0.1:3000` by default. Set `CORS_ORIGINS` to a comma-separated list of trusted origins before using the backend beyond a local demo.
