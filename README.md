# CloudShield

Local infrastructure monitoring and incident detection lab.

## Architecture
Python HTTP service → Prometheus scraper and alert rules → Grafana visualization.

## Setup and build
Install Python 3.11+ and Docker Compose. Clone this repository and enter its directory.

```sh
python -m unittest discover -v
docker compose up --build -d
```

## Working
Open http://localhost:8000/metrics, http://localhost:9090 (Prometheus), and http://localhost:3000 (Grafana; default local admin credentials, change on first login). In Grafana Explore select Prometheus and query `cloudshield_up`. Run `docker compose stop app` and inspect `up{job="cloudshield"}` in Prometheus. After one minute the ServiceUnavailable alert should fire. Restart with `docker compose start app`. No external notification delivery is configured.

## Cleanup
`docker compose down`

## Testing
CI runs unit tests, Compose validation, image build and an HTTP smoke check. Full stack execution and alert behavior must be verified in a Docker environment. This is a local learning lab, not a production-hardened service.

<!-- Original initialization README -->
# CloudShield

Compare a local directory with a trusted SHA-256 baseline. The CLI reports added, removed and modified regular files as JSON. It runs offline using Python 3.11+ and the standard library.

## Try it

From the repository root, run these commands in a fresh working directory containing the script.

```sh
mkdir sample
echo first > sample/app.txt
python3 cloudshield.py baseline sample baseline.json
echo second > sample/app.txt
python3 cloudshield.py check sample baseline.json
```

The check lists `app.txt` under `modified`. Exit status 0 means unchanged, 1 means changes and 2 means an input or filesystem error. Baseline creation requires a fresh output filename outside the monitored tree. Protect the baseline separately. Checks compare content, skip symlinks and special files, and work best on a directory that is stable throughout the scan.

## Tests

Run `python3 -m unittest -v` in the repository root.
