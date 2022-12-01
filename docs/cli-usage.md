# CLI Notes

The CLI is currently a small helper that:

1. Loads the draft themes from `data/mock_themes.json`.
2. Picks one of the themes at random.
3. Renders a short entry with a timestamp and saves it under `logs/latest-entry.md`.
4. Prints a quick confirmation so I know the run finished.

Future tweaks:

- Swap the theme picker with a weighted sampler based on difficulty.
- Allow me to pass a note string instead of relying purely on canned notes.
