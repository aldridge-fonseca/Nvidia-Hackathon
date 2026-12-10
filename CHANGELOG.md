# Changelog

Notable CrisisVision changes are documented here. The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]

### Changed

- Reworked the repository as a post-hackathon public prototype.
- Consolidated technical documentation under `docs/`.
- Rewrote setup, integration, testing, and project-status documentation.
- Removed duplicate legacy frontend pages and duplicate backend documentation/license files.
- Enabled backend CORS for local frontend development and parallelized intelligence-service calls.

## [1.0.0] - 2025-10-29

### Added

- Initial CrisisVision hackathon prototype.
- FastAPI orchestrator with NVIDIA NIM integration.
- Five deterministic mock intelligence services: weather, maps, news, social, and resources.
- Two-stage decision/response model workflow.
- Next.js demo interface with scripted false-alarm and emergency walkthroughs.
- Docker Compose setup for local backend services.
- Emergency-procedure knowledge text and prompt documentation.
