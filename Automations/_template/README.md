# <Automation name>

Copy this folder to `Automations/<short-name>/`, fill in every part, then add a row to the index in [`Automations/README.md`](../README.md).

- **What it does:** <one line>
- **Starts by:** by hand / schedule / workflow (`.github/workflows/<file>.yml`)
- **Inputs:** <what it reads>
- **Outputs:** <exact folder it writes to, relative to the repo root>
- **Cost:** <free, or the paid service, price and the cap per run>
- **Secrets it needs:** <environment variable names only, never the values>
- **Status:** Draft / Running / Paused

## Run

```
python Automations/<short-name>/run.py --dry-run
python Automations/<short-name>/run.py
```

## Stop

- <how to stop it, or how to turn off its schedule>

## Log

| Date | What changed | Why |
|---|---|---|
