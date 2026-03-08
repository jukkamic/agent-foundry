---
status: completed
priority: p2
issue_id: 003
tags: [code-review, security, dependencies]
dependencies: []
date_created: 2026-03-08
---

# Missing requirements.txt with Pinned Versions

## Problem Statement

Dependencies are installed in the devcontainer without version constraints, creating reproducibility issues and potential supply chain risks.

## Findings

**Source:** security-sentinel

**Current state (`.devcontainer.json`):**
```json
"postCreateCommand": "pip install requests"
```

**Issues:**
- No version pinning - unpredictable behavior if `requests` changes
- No way to reproduce exact environment
- Supply chain attack risk if malicious version published
- OWASP A06:2021 - Vulnerable and Outdated Components

## Proposed Solutions

### Option 1: Create requirements.txt (Recommended)

**Pros:**
- Reproducible builds
- Version control for dependencies
- Easy to audit and update

**Cons:**
- One extra file to maintain

**Effort:** Small (2 minutes)
**Risk:** Low

**Create `helsinki-snow-sentinel/requirements.txt`:**
```
requests==2.31.0
```

**Update `.devcontainer.json`:**
```json
"postCreateCommand": "pip install -r requirements.txt"
```

### Option 2: Pin in devcontainer directly

**Pros:**
- Fewer files

**Cons:**
- Not standard Python practice
- Harder to update systematically

**Effort:** Small (1 minute)
**Risk:** Low

## Recommended Action

Implement Option 1 - create `requirements.txt` with current stable version.

## Technical Details

**Affected files:**
- Create: `helsinki-snow-sentinel/requirements.txt`
- Modify: `helsinki-snow-sentinel/.devcontainer.json`

## Acceptance Criteria

- [ ] `requirements.txt` created with `requests==2.31.0`
- [ ] `.devcontainer.json` updated to use `pip install -r requirements.txt`
- [ ] Container rebuilds successfully with pinned version

## Work Log

| Date | Action | Notes |
|------|--------|-------|
| 2026-03-08 | Issue identified | Security review by security-sentinel agent |

## Resources

- PR: feat/mock-cli-flag
- Commit: 1dd1e08
- OWASP A06:2021 - Vulnerable and Outdated Components
