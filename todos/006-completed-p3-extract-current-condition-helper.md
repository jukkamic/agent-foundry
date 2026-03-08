---
status: completed
priority: p3
issue_id: 006
tags: [code-review, quality, dry]
dependencies: []
date_created: 2026-03-08
---

# Extract Duplicate current_condition Access to Helper

## Problem Statement

The pattern `weather_data["current_condition"][0]` appears three times with slight variations, violating DRY principle.

## Findings

**Source:** pattern-recognition-specialist

**Locations:**
| Line | Context | Variation |
|------|---------|-----------|
| 71 | `is_snowing()` | Uses `.get()` with default `[{}]` |
| 102 | `log_vibe_check()` | Direct access with `[0]` |
| 169 | `main()` | Direct access with `[0]` |

## Proposed Solutions

### Option 1: Extract Helper Function (Recommended)

**Effort:** 2 minutes
**Risk:** Low

```python
def get_current_conditions(weather_data):
    """Safely extract current conditions from weather data."""
    return weather_data.get("current_condition", [{}])[0]
```

### Option 2: Leave As-Is

The duplication is minimal (3 occurrences) and each has slightly different error handling needs.

**Effort:** None
**Risk:** None

## Recommended Action

Consider Option 1 for better code consistency, but low priority.

## Technical Details

**Affected files:**
- `helsinki-snow-sentinel/sentinel.py` lines 71, 102, 169

## Acceptance Criteria

- [ ] Helper function `get_current_conditions()` created
- [ ] All three call sites updated to use helper
- [ ] Tests pass

## Work Log

| Date | Action | Notes |
|------|--------|-------|
| 2026-03-08 | Issue identified | Pattern recognition review |

## Resources

- PR: feat/mock-cli-flag
