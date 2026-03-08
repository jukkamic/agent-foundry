# Helsinki Snow Sentinel

Check Helsinki's weather and log a vibe check when it's snowing.

## Usage

```
/snow-check
```

## What it does

1. Fetches current weather for Helsinki, Finland
2. If snow is detected, appends a "Vibe Check" entry to `vibe_check.md`
3. Reports current conditions regardless

## API

Uses the free wttr.in API - no API key required!

## Files

- `sentinel.py` - Run this to check weather and potentially log vibes
- `vibe_check.md` - Log of all snow day vibe checks
