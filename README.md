# What is this service?

This service helps players choose the best hero or champion for their Dota 2 or League of Legends matches.

It queries public APIs, analyzes both allied and enemy picks, and recommends the most suitable heroes for your role.

## Running locally

Run commands from the repository root, the directory containing `app/` and
`docker-compose.yml`. Use Python 3.13 in a virtual environment.

```sh
python -m pip install -r app/requirements.txt
python -m app.main
```

For auto-reload, run `python -m uvicorn app.main:app --reload`.
To check imports without starting a server, run `python -c "import app.main"`.

Use imports rooted at `app`, such as `from app.schemas.dota import DotaRequest`.
In `app.routers.dota`, a single dot refers to `app.routers`, so
`from .schemas.dota` would look for `app.routers.schemas.dota`.
Running `python -m app.main` keeps the same package structure locally and in Docker.

## Docker and deployment

```sh
docker compose up --build --wait --wait-timeout 60
docker compose ps
docker compose logs --tail=100 backend
```

Check [the health endpoint](http://127.0.0.1:8000/health).
Use `docker compose down` to stop the local stack.
The build context is the repository root. Docker copies `app/` to `/srv/app/`
and starts Python from `/srv`.

The STRATZ client needs `STRATZ_API_KEY` when constructed. Set it in the
environment or in an untracked `.env` next to `docker-compose.yml` on each
machine that needs it, including the VPS. The health check works without a key
and does not test recommendations or contact STRATZ.

GitHub Actions runs the Compose startup check for pull requests to `main`
and before deploying `main`. The VPS needs Docker Compose with support for
`up --wait --wait-timeout`. A failed startup prints backend logs and fails the job.

# Endpoints

As of now:
- "/" just basic info
- "/health" service health

# Plans

Most important:
- Make League of Legends endpoint
- Make Dota 2 endpoint
- Build a Google Sheet serving as a client
- Deploy on my VPS
