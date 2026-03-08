---
status: completed
priority: p3
issue_id: 007
tags: [code-review, quality, type-hints, agent-native]
dependencies: []
date_created: 2026-03-08
---

# Add Type Hints for Better Agent/IDE Understanding

## Problem Statement

The code lacks type hints, making it harder for agents and IDEs to understand the API contracts.

## Findings

**Source:** agent-native-reviewer

**Key areas needing type hints:**
- `main(weather_fetcher=None)` - what callable type is expected?
- `get_weather()` - what dict structure is returned?
- Mock data shape not documented

## Proposed Solutions

### Option 1: Add TypedDict and Type Hints (Recommended)

**Effort:** 5 minutes
**Risk:** Low

```python
from typing import Callable, Optional, TypedDict

class WeatherCondition(TypedDict):
    temp_C: str
    FeelsLikeC: str
    humidity: str
    windspeedKmph: str
    weatherCode: str
    weatherDesc: list[dict[str, str]]

class WeatherData(TypedDict):
    current_condition: list[WeatherCondition]

def get_weather() -> WeatherData:
    ...

def main(weather_fetcher: Optional[Callable[[], WeatherData]] = None) -> None:
    ...
```

## Recommended Action

Add type hints if planning to grow the codebase. Skip for now if keeping it simple.

## Technical Details

**Affected files:**
- `helsinki-snow-sentinel/sentinel.py` - multiple functions

## Acceptance Criteria

- [ ] TypedDict defined for weather data structure
- [ ] Type hints added to main functions
- [ ] mypy passes (if added to CI)

## Work Log

| Date | Action | Notes |
|------|--------|-------|
| 2026-03-08 | Issue identified | Agent-native review |

## Resources

- PR: feat/mock-cli-flag
