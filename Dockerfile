FROM ghcr.io/astral-sh/uv:python3.15-trixie-slim

# Sync the project into a new environment, asserting the lockfile is up to date
WORKDIR /app

COPY pyproject.toml uv.lock ./
# Disable development dependencies
ENV UV_NO_DEV=1
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked --no-install-project
# Copy the project into the image
COPY . /app
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --locked



ENV PATH="/app/.venv/bin:$PATH"
CMD ["aungmk"]