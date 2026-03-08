---
status: completed
priority: p2
issue_id: 001
tags: [code-review, simplicity, architecture]
dependencies: []
date_created: 2026-03-08
---

# Over-Engineered Dependency Injection Pattern

## Problem Statement

The `weather_fetcher` parameter with lambda indirection in `main()` is unnecessary complexity for this use case. A simple boolean flag achieves the same goal with less cognitive overhead and cleaner code.

## Findings

**Source:** code-simplicity-reviewer, pattern-recognition-specialist

**Current implementation (lines 146, 161, 184):**
```python
def main(weather_fetcher=None):
    fetch_weather = weather_fetcher or get_weather
    weather = fetch_weather()

# Call site
weather_fetcher = lambda: MOCK_SNOWY_WEATHER if args.mock else None
main(weather_fetcher=weather_fetcher)
```

**Issues:**
- Lambda returns `None` when not mocking, triggering fallback via `or`
- Callable abstraction adds cognitive overhead
- No unit tests exist to justify DI pattern
- YAGNI violation - flexibility for test infrastructure that doesn't exist

## Proposed Solutions

### Option 1: Simple Boolean Flag (Recommended)

**Pros:**
- Removes lambda, removes parameter indirection
- Code path is obvious at a glance
- Easier to understand and maintain

**Cons:**
- Less flexible for future test infrastructure

**Effort:** Small (5 minutes)
**Risk:** Low

```python
def main(mock=False):
    weather = MOCK_SNOWY_WEATHER if mock else get_weather()
    # ... rest of function

# Call site
main(mock=args.mock)
```

### Option 2: Keep Current Pattern

**Pros:**
- No code changes needed
- More flexible for future testing

**Cons:**
- Over-engineered for current use case
- Lambda adds cognitive overhead

**Effort:** None
**Risk:** None

## Recommended Action

Replace with Option 1 (simple boolean flag). The DI pattern is premature abstraction.

## Technical Details

**Affected files:**
- `helsinki-snow-sentinel/sentinel.py` lines 146, 161, 184

**LOC impact:** -3 lines (removes lambda, simplifies main signature)

## Acceptance Criteria

- [ ] `main()` accepts `mock: bool` parameter instead of `weather_fetcher`
- [ ] Lambda removed from `__main__` block
- [ ] `--mock` flag still works correctly
- [ ] All existing behavior preserved

## Work Log

| Date | Action | Notes |
|------|--------|-------|
| 2026-03-08 | Issue identified | Code review by simplicity-reviewer agent |

## Resources

- PR: feat/mock-cli-flag
- Commit: 1dd1e08
