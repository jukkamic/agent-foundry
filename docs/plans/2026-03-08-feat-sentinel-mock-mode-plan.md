---
title: Add --mock CLI Flag for Sentinel Testing
type: feat
status: completed
date: 2026-03-08
---

# Add --mock CLI Flag for Sentinel Testing

## Overview

Implement a test mode for the Helsinki Snow Sentinel by introducing a `--mock` CLI flag that bypasses the live wttr.in API and injects a simulated snow payload. This enables development testing without network dependencies while keeping the core processing logic completely unchanged.

## Problem Statement / Motivation

Currently, testing the sentinel requires:
1. A live network connection to wttr.in
2. Waiting for actual snow conditions to test the snow-logging path
3. No way to verify the vibe-check logging flow deterministically

A mock mode solves these problems by:
- Enabling offline development and testing
- Guaranteeing snow detection for testing the full logging pipeline
- Providing reproducible test scenarios

## Proposed Solution

Add a `--mock` CLI flag using Python's `argparse` with `action='store_true'`. When enabled, inject a hardcoded snow payload at -2°C instead of calling the live API. The mock data flows through the existing `is_snowing()` and `log_vibe_check()` functions unchanged.

### Key Constraint

**The core logic must remain untouched.** Mock data is injected at the data-fetching layer only. All downstream processing (`is_snowing`, `log_vibe_check`, `get_vibe`) processes the mock data naturally as if it came from the real API.

## Technical Approach

### Injection Point

**File:** `helsinki-snow-sentinel/sentinel.py`
**Line 130:** Where `weather = get_weather()` is called in `main()`

### Implementation Strategy

1. **Add argparse** at module level (after imports)
2. **Create mock data constant** matching wttr.in response structure
3. **Refactor main()** to accept optional `weather_fetcher` parameter (dependency injection)
4. **Wire CLI flag** to inject mock fetcher when `--mock` is present

### Mock Data Structure

Must match the wttr.in API response structure exactly:

```python
MOCK_SNOWY_WEATHER = {
    "current_condition": [{
        "temp_C": "-2",
        "FeelsLikeC": "-6",
        "humidity": "88",
        "windspeedKmph": "12",
        "weatherCode": "326",  # Light snow
        "weatherDesc": [{"value": "Light snow"}]
    }]
}
```

### Code Changes

#### sentinel.py (modified)

```python
#!/usr/bin/env python3
"""
Helsinki Snow Sentinel

Checks Helsinki weather and logs a "Vibe Check" when it's snowing.
Uses the free wttr.in API - no API key required.
"""

import argparse
import requests
from datetime import datetime
from pathlib import Path

# Configuration
VIBE_LOG = Path(__file__).parent / "vibe_check.md"

# Snow detection constants (unchanged)
SNOW_CODES = {
    227, 228, 317, 323, 324, 335, 336, 337, 338,
    350, 352, 353, 356, 359, 362, 365, 368,
    371, 374, 377, 179, 182, 185, 227, 230,
    323, 326, 329, 332, 335, 338,
}
SNOW_KEYWORDS = {"snow", "sleet", "blizzard", "ice pellets", "freezing"}

# Mock data for testing
MOCK_SNOWY_WEATHER = {
    "current_condition": [{
        "temp_C": "-2",
        "FeelsLikeC": "-6",
        "humidity": "88",
        "windspeedKmph": "12",
        "weatherCode": "326",
        "weatherDesc": [{"value": "Light snow"}]
    }]
}


def parse_args():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Helsinki Snow Sentinel - Monitors weather and logs snow vibes"
    )
    parser.add_argument(
        '--mock',
        action='store_true',
        help='Use mock weather data for testing (simulates snow at -2°C)'
    )
    return parser.parse_args()


def get_weather():
    """Fetch current weather for Helsinki using wttr.in API (no key needed)."""
    url = "https://wttr.in/Helsinki"
    params = {"format": "j1"}

    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    return response.json()


# is_snowing(), get_vibe(), log_vibe_check(), initialize_log() remain UNCHANGED


def main(weather_fetcher=None):
    """
    Main entry point for the sentinel.

    Args:
        weather_fetcher: Optional callable returning weather data.
                        If None, uses the real get_weather() function.
    """
    print("🌨️  Helsinki Snow Sentinel activated...")

    try:
        initialize_log()

        # Dependency injection: use provided fetcher or default to real API
        fetch_weather = weather_fetcher or get_weather
        print("   Fetching Helsinki weather...")
        weather = fetch_weather()

        if is_snowing(weather):
            log_vibe_check(weather)
        else:
            current = weather["current_condition"][0]
            description = current["weatherDesc"][0]["value"]
            temp = current["temp_C"]
            print(f"   No snow today. Currently: {description} at {temp}°C")
            print("   Standing by for snow...")

    except Exception as e:
        print(f"❌ Error: {e}")
        raise


if __name__ == "__main__":
    args = parse_args()

    # Inject mock weather fetcher if --mock flag is set
    weather_fetcher = lambda: MOCK_SNOWY_WEATHER if args.mock else None

    main(weather_fetcher=weather_fetcher)
```

## Acceptance Criteria

- [x] `.venv/bin/python sentinel.py` runs normally with live API (existing behavior preserved)
- [x] `.venv/bin/python sentinel.py --mock` uses mock data instead of calling wttr.in
- [x] Mock data triggers snow detection (passes through `is_snowing()`)
- [x] Mock data gets logged to `vibe_check.md` via `log_vibe_check()` (unchanged code path)
- [x] Mock temperature is -2°C with "Light snow" description
- [x] `--help` flag documents the new `--mock` option
- [x] CLAUDE.md updated with testing instructions
- [x] README.md updated to mention mock mode capability

## Testing Commands

```bash
# Run with live API (existing behavior)
.venv/bin/python helsinki-snow-sentinel/sentinel.py

# Run with mock data (new testing mode)
.venv/bin/python helsinki-snow-sentinel/sentinel.py --mock

# Verify help output
.venv/bin/python helsinki-snow-sentinel/sentinel.py --help
```

## Dependencies & Risks

| Risk | Mitigation |
|------|------------|
| Breaking existing behavior | No changes to core functions (`is_snowing`, `log_vibe_check`, `get_vibe`) |
| Mock data drift from real API | Keep mock structure minimal, match exactly what's consumed |
| argparse complexity | Use simple `action='store_true'` pattern |

## Documentation Updates

### CLAUDE.md additions:

```markdown
## Testing

Run with mock data to test the snow detection and logging flow:

\`\`\`bash
.venv/bin/python sentinel.py --mock
\`\`\`

This bypasses the live API and injects simulated snow data at -2°C.
```

### README.md additions:

Add to the Helsinki Snow Sentinel section:

```markdown
### Testing

The sentinel supports a mock mode for testing without network access:

\`\`\`bash
.venv/bin/python sentinel.py --mock
\`\`\`

This simulates snow conditions at -2°C, triggering the full vibe-check logging flow.
```

## Sources & References

### Internal References
- Current implementation: `helsinki-snow-sentinel/sentinel.py:33-148`
- Weather data structure: `sentinel.py:33-40` (get_weather return)
- Data consumption: `sentinel.py:43-58` (is_snowing), `sentinel.py:74-103` (log_vibe_check)

### External References
- [Python argparse: action='store_true'](https://docs.python.org/3/library/argparse.html#action)
- [Dependency Injection in Python](https://python-dependency-injector.ets-labs.org/introduction/di_in_python.html)
