# Hackathon submission context

CrisisVision was originally built as an NVIDIA hackathon prototype. The repository does not record the exact event name, submission deadline, team roster, judging criteria, or final placement, so those details are intentionally not restated here.

## Original concept

Emergency situations produce fragmented signals across weather, maps, official reports, social posts, and emergency-resource systems. CrisisVision proposed a multi-step AI workflow that would collect those signals, classify whether a report looked like a real emergency or a false alarm, and present either reassurance or evacuation guidance.

## What was built during the hackathon

- A Next.js demo interface with scripted false-alarm and real-emergency walkthroughs.
- A FastAPI orchestrator.
- Five local mock intelligence services: weather, maps, news, social, and resources.
- A two-stage NVIDIA NIM workflow: fast triage followed by detailed response generation.
- Dockerfiles and Docker Compose configuration for the backend services.
- Screenshot walkthroughs and an architecture diagram.

## Post-hackathon status

The project is now presented as a public prototype and post-hackathon cleanup. The cleanup focuses on accurate documentation, removal of duplicate scratch files, clearer setup instructions, and explicit limitations.

## Important scope note

The intelligence services currently return deterministic mock data. CrisisVision is not connected to live emergency systems and must not be used as a substitute for emergency services.
