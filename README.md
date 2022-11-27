# NightlyLedger

NightlyLedger is a solo ledger that captures freelance hustle data, nightly energy levels, and ideas for the next sprint. It treats each entry as a short journal plus structured metadata, then surfaces summaries tuned for late-night reflection.

## Pillars
- **Journal entries** mirror the kind of notes I leave after a day of freelance work.
- **Energy tracking** tags each log with physical and mental hours.
- **Sprint planning** keeps tabs on undone tasks, especially the ones I want to revisit the next night.

## Stack
- Python for backend logic (data modeling and logging helpers)
- Markdown + JSON for documents and configuration snippets

## Usage Tactics
- `python -m nightlyledger.cli --hours 3 --tasks "write,review"` appends an entry to `data/nightly.json`.
- Drop `examples/journal_sample.py` in a nightly cron to seed backlog data, then run the CLI to add real reflections.

## Next Steps
1. Define data types and persistence helpers.
2. Build scripts that append nightly entries.
3. Create a CLI stub for querying recent streaks.
