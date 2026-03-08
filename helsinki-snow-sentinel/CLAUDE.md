# Helsinki Snow Sentinel

A weather monitoring agent that checks Helsinki's weather and logs a "Vibe Check" to a markdown file when it detects snow. Uses the free wttr.in API - no API key required.

## What it does

1. Fetches current weather data for Helsinki, Finland
2. Checks if precipitation is snow
3. If snowing, logs a "Vibe Check" entry to `vibe_check.md`

## Usage

```bash
python sentinel.py
```

## Vibe Check Format

When snow is detected, the following is appended to `vibe_check.md`:

```markdown
## Vibe Check - YYYY-MM-DD HH:MM

❄️ It's snowing in Helsinki! Current temp: X°C

Vibe: [Cozy / Magical / Winter Wonderland / etc.]
```

## Files

- `sentinel.py` - Main script that checks weather and logs vibes
- `vibe_check.md` - Generated log of snow day vibe checks

## Testing

Run with mock data to test the snow detection and logging flow:

```bash
.venv/bin/python sentinel.py --mock
```

This bypasses the live API and injects simulated snow data at -2°C. 