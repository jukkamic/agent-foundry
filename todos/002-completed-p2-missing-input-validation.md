---
status: completed
priority: p2
issue_id: 002
tags: [code-review, security, validation]
dependencies: []
date_created: 2026-03-08
---

# Missing Input Validation on API Responses

## Problem Statement

The code trusts that `weatherCode` and other fields from the wttr.in API will be valid without proper validation. Malformed data could cause unhandled exceptions or unexpected behavior.

## Findings

**Source:** security-sentinel

**Vulnerable locations:**
- Line 74: `weather_code = int(current.get("weatherCode", 0))`
- Lines 103-104: `temp = float(current["temp_C"])`

**Risks:**
- If wttr.in API returns malformed data (service changes, corruption, MITM), exceptions crash the app
- No bounds checking on temperature or weather codes
- Potential for unexpected behavior if data types don't match expectations

**OWASP Category:** A03:2021 - Injection (related to improper input validation)

## Proposed Solutions

### Option 1: Add Safe Conversion Helpers (Recommended)

**Pros:**
- Graceful handling of malformed data
- Bounds checking prevents extreme values
- Reusable across the codebase

**Cons:**
- Adds ~20 lines of helper code

**Effort:** Small (10 minutes)
**Risk:** Low

```python
def safe_int(value, default=0, min_val=None, max_val=None):
    """Safely convert value to int with validation."""
    try:
        val = int(value)
        if min_val is not None and val < min_val:
            return default
        if max_val is not None and val > max_val:
            return default
        return val
    except (ValueError, TypeError):
        return default

def safe_float(value, default=0.0, min_val=None, max_val=None):
    """Safely convert value to float with validation."""
    try:
        val = float(value)
        if min_val is not None and val < min_val:
            return default
        if max_val is not None and val > max_val:
            return default
        return val
    except (ValueError, TypeError):
        return default
```

### Option 2: Add API Response Schema Validation

**Pros:**
- Catches structural issues early
- More comprehensive validation

**Cons:**
- More code to maintain
- May be overkill for simple use case

**Effort:** Medium (20 minutes)
**Risk:** Low

## Recommended Action

Implement Option 1 with basic bounds:
- Weather codes: 0-999
- Temperature: -100 to 60 (Celsius)

## Technical Details

**Affected files:**
- `helsinki-snow-sentinel/sentinel.py` lines 74, 103-104

## Acceptance Criteria

- [ ] `safe_int()` helper function added
- [ ] `safe_float()` helper function added
- [ ] Weather code conversion uses `safe_int()` with bounds
- [ ] Temperature conversion uses `safe_float()` with bounds
- [ ] Tests pass with malformed data

## Work Log

| Date | Action | Notes |
|------|--------|-------|
| 2026-03-08 | Issue identified | Security review by security-sentinel agent |

## Resources

- PR: feat/mock-cli-flag
- Commit: 1dd1e08
- OWASP A03:2021 - Injection
