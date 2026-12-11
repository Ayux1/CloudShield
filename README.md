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
