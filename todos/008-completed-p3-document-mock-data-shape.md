---
status: completed
priority: p3
issue_id: 008
tags: [code-review, documentation, agent-native]
dependencies: []
date_created: 2026-03-08
---

# Document Mock Data Shape in main() Docstring

## Problem Statement

Agents (and developers) don't know what shape of data the `weather_fetcher` callable should return without reading source code.

## Findings

**Source:** agent-native-reviewer

The `main()` docstring exists but lacks:
- Expected shape of weather data
- Example usage
- What keys are required

## Proposed Solutions

### Option 1: Enhance Docstring (Recommended)

**Effort:** 2 minutes
**Risk:** None

```python
def main(weather_fetcher=None):
    """
    Main entry point for the sentinel.

    Args:
        weather_fetcher: Optional callable returning weather data.
                        Should return a dict matching wttr.in format:
                        {
                            "current_condition": [{
                                "temp_C": str,
                                "FeelsLikeC": str,
                                "humidity": str,
                                "windspeedKmph": str,
                                "weatherCode": str,
                                "weatherDesc": [{"value": str}]
                            }]
                        }
                        If None, uses the real get_weather() function.

    Example:
        >>> mock = lambda: {"current_condition": [{"temp_C": "-5", ...}]}
        >>> main(weather_fetcher=mock)
    """
```

## Recommended Action

Enhance docstring for better discoverability. Low priority.

## Technical Details

**Affected files:**
- `helsinki-snow-sentinel/sentinel.py` main() docstring

## Acceptance Criteria

- [ ] Docstring documents expected weather data shape
- [ ] Example usage provided

## Work Log

| Date | Action | Notes |
|------|--------|-------|
| 2026-03-08 | Issue identified | Agent-native review |

## Resources

- PR: feat/mock-cli-flag
