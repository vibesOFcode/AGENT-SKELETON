# agent-serveur

# Install virtual environment

## Windows (PowerShell):

```sh
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Linux (WSL):

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

# Lint command

```sh
# Check ruff_check error
ruff check .
# Update a part of ruff_check error
ruff check . --fix

# Check ruff_format error
ruff format . --check
# Update ruff_format error
ruff format .
```

## Build and run locally without docker

This project can be started with Docker Compose. The compose file launches:

- the backend agent on port `8080`

```sh
python src/main.py
```

Then open the API in your browser:

```sh
http://localhost:8080/docs
```

## Run with docker

The agent runs inside the compose network with the host URL defined in `docker-compose.yml` in dashboard (cf readme dashboard).
By default, the container is exposed on `http://localhost:8080` on the host machine.


## Notes

- The agent is exposed on `http://localhost:8080` on the host machine.
- The API documentation is available at `http://localhost:8080/docs`.
- If you want the backend to report a different host identity, update `AGENT_IP` in the compose environment or the server variables used by the service.
