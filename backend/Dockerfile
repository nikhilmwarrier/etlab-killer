FROM python:3.11-slim

# Copy uv directly from the official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Tell uv to create the virtual environment outside the /app folder.
# This ensures your local bind mount doesn't overwrite the installed dependencies.
ENV UV_PROJECT_ENVIRONMENT=/venv
ENV PATH="/venv/bin:$PATH"

# Copy your project definitions
COPY pyproject.toml uv.lock* ./

# Sync dependencies without trying to install the project itself yet
RUN uv sync --no-install-project

# The actual python code will be mounted into /app by docker compose
