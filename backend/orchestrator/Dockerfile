FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
# Install runtime deps (curl used by Docker healthchecks) and Python deps
RUN apt-get update \
	&& apt-get install -y --no-install-recommends curl \
	&& rm -rf /var/lib/apt/lists/* \
	&& pip install --no-cache-dir -r requirements.txt

COPY main.py prompts.py knowledge.py ./

EXPOSE 8000

CMD ["python", "main.py"]
