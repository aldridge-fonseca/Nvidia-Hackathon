# LLM prompt reference

The authoritative prompt templates live in [`backend/orchestrator/prompts.py`](../backend/orchestrator/prompts.py). This document summarizes how they are used so the templates only have one source of truth.

## Two-stage workflow

### Stage 1: triage decision

- System prompt: `DECISION_SYSTEM_PROMPT`
- User prompt builder: `build_decision_prompt`
- Default model: `DECISION_MODEL=nvidia/nemotron-mini-4b-instruct`
- Expected output: compact JSON with `is_emergency`, `emergency_type`, `confidence`, and `reasoning`

### Stage 2: detailed response

- False-alarm system prompt: `SYSTEM_PROMPT_FALSE_ALARM`
- False-alarm user prompt builder: `build_false_alarm_prompt`
- Emergency system prompt: `SYSTEM_PROMPT_EMERGENCY`
- Emergency user prompt builder: `build_emergency_prompt`
- Default model: `RESPONSE_MODEL=nvidia/nemotron-4-340b-instruct`

The emergency prompt requests a five-step evacuation plan with coordinates, blocked routes, shelter information, and emergency contacts. The false-alarm prompt requests an assessment, confidence, reasoning, data-source summary, and suggested actions.

## Maintenance rules

- Edit prompts in `backend/orchestrator/prompts.py`, not in copied documentation.
- Keep response-format requirements explicit because the backend parses model output as JSON.
- Preserve language that makes uncertainty and source evidence visible.
- Review emergency-safety wording carefully before changing it.

## Safety note

These prompts are part of a prototype. They have not been validated for real-world emergency response and should not be presented as a substitute for official emergency guidance.
