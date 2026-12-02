# SafeAI DevOps Service

A small, beginner-friendly FastAPI service for practicing application packaging, container health checks, restart policies, and automated tests. It uses only local tools and has no cloud or paid-service dependency.

## What the service does

- `GET /` returns a welcome message, service name, version, and docs path.
- `GET /health` returns `{"status":"healthy"}` when the app can answer requests.
- FastAPI also provides interactive API documentation at `/docs`.

## Requirements

Choose either way to run the app:

- **Docker route:** Docker Desktop (or Docker Engine) with the `docker compose` command.
- **Python route:** Python 3.10 or newer and pip. A virtual environment is recommended.

The app listens on port `8000`.

## Start with Docker Compose

Run these commands from this project folder:

```bash
docker compose up -d
```

Compose reads `docker-compose.yml`; `up` creates and starts the service; `-d` runs it in the background; and Compose builds the image from the Dockerfile when needed. Add `--build` after `-d` to force a rebuild after changing the app. The Compose `restart: unless-stopped` policy restarts the container after a crash or Docker daemon restart, unless you explicitly stopped it.

Open <http://localhost:8000/> for the welcome response, <http://localhost:8000/health> for health, and <http://localhost:8000/docs> for interactive API docs.

### Check and view the container

```bash
docker compose ps
docker compose logs -f
```

`ps` shows whether the container is running and its health state. `logs -f` follows the app's output; press Ctrl+C to stop following logs (the container keeps running).

Docker runs the configured health check every 30 seconds. It requests `/health`, allows 3 seconds for a response, waits 5 seconds before the first check, and marks the container unhealthy after 3 failed checks. A health check reports state; it does not itself restart an unhealthy process. The restart policy handles process/container exits.

### Stop the service

```bash
docker compose down
```

`down` stops and removes the project container and network. It does not remove the built image. To stop without removing the container, run `docker compose stop`; resume it with `docker compose start`.

## Run locally with Python (optional)

Create and activate an isolated environment, then install dependencies:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Then install and start the app:

```bash
python -m pip install -r requirements.txt
uvicorn main:app --reload
```

`-r` tells pip to read the dependency list. `uvicorn` is the web server. `main:app` means “the `app` object in `main.py`.” `--reload` restarts the local development server after code changes. Visit the same URLs above. Press Ctrl+C to stop it.

## Run automated tests

Install the requirements (they include pytest and the HTTP client used by FastAPI's TestClient), then run:

```bash
python -m pytest -v
```

Pytest discovers `test_main.py`. The tests send in-process HTTP requests through FastAPI's `TestClient`, then check the response codes and JSON fields for both endpoints. `-v` prints each test name and result. A passing run ends with `2 passed`.

## Troubleshooting

- **Port 8000 is already in use:** stop the other app using port 8000, or change the left side of the Compose port mapping (for example `"8001:8000"`) and open `http://localhost:8001/`.
- **Docker command is unavailable:** install/start Docker Desktop or Docker Engine, then confirm `docker compose version` works.
- **Container exits or stays unhealthy:** inspect `docker compose logs`; then check `docker compose ps` and confirm port 8000 is free.
- **`docker kill` says no such container after `docker compose down`:** this is expected because `down` removes the container. Start it again with `docker compose up -d`, then use `docker compose ps` to confirm it is running. Use `docker compose stop` if you want to stop the container without removing it.
- **Python import or package errors:** activate the virtual environment and rerun `python -m pip install -r requirements.txt`.
- **PowerShell blocks environment activation:** use `python -m pip` directly after creating the environment, or choose the Docker route.
- **Want a clean rebuild:** run `docker compose down` followed by `docker compose up -d`.

## File guide

- `main.py` defines the FastAPI application and both routes.
- `test_main.py` verifies the welcome and health responses.
- `requirements.txt` lists the Python packages needed by the app and tests.
- `Dockerfile` describes how Docker installs the packages, copies the app, starts Uvicorn, and checks health.
- `docker-compose.yml` defines the service, port mapping, crash restart policy, and container health check.
- `.dockerignore` keeps local caches and virtual environments out of the image build context.
- `.gitignore` keeps local environments and generated test files out of version control.
- `README.md` is this setup and learning guide.




