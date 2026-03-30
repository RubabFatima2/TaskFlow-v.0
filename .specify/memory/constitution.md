# Todo-App Constitution

<!--
Sync Impact Report:
Version: 1.0.0 (Initial constitution)
Modified Principles: N/A (new constitution)
Added Sections: Core Principles (4), Development Standards, Quality Gates, Governance
Removed Sections: N/A
Templates Status:
  ✅ plan-template.md - reviewed, aligns with principles
  ✅ spec-template.md - reviewed, aligns with principles
  ✅ tasks-template.md - reviewed, aligns with principles
  ✅ command files - reviewed, no agent-specific references to update
Follow-up TODOs: None
-->

## Core Principles

### I. Test-First Development (NON-NEGOTIABLE)

TDD is mandatory for all feature work:
- Tests MUST be written before implementation code
- Red-Green-Refactor cycle strictly enforced: write failing test → implement minimal code to pass → refactor
- No feature is complete without passing tests
- Test coverage for edge cases, error paths, and happy paths required

**Rationale**: Test-first ensures correctness from the start, prevents regressions, and serves as living documentation. It catches design issues early when they're cheapest to fix.

### II. Simplicity & YAGNI

Build only what is needed now, avoid speculative features:
- Implement the simplest solution that solves the current problem
- No abstractions until proven necessary by at least 3 use cases
- Prefer explicit code over clever code
- Delete unused code immediately; don't comment it out
- Reject features that don't have clear, immediate user value

**Rationale**: Complexity is the enemy of maintainability. Every line of code is a liability. Simple systems are easier to understand, test, debug, and evolve.

### III. Data Integrity

User data is sacred and must never be lost:
- All data mutations MUST be atomic operations
- Implement write-ahead logging or equivalent for persistence
- Validate data before writing; reject invalid states
- Provide clear error messages when operations fail
- Support backup and recovery mechanisms
- Never silently discard user input

**Rationale**: A todo app that loses tasks is worthless. Users must trust that their data is safe. Data integrity failures destroy user confidence and are often unrecoverable.

### IV. CLI-First Design

The application is a command-line tool with text-based interaction:
- Accept input via command-line arguments and/or stdin
- Output results to stdout in human-readable format
- Errors and warnings go to stderr
- Support both interactive and scriptable usage
- Exit codes follow Unix conventions (0=success, non-zero=error)
- Provide `--help` and `--version` flags

**Rationale**: CLI tools are composable, scriptable, and integrate naturally into developer workflows. Text-based I/O ensures debuggability and enables automation.

## Development Standards

### Code Quality
- Python 3.13+ required
- Type hints mandatory for all function signatures
- Docstrings required for public APIs
- Follow PEP 8 style guidelines
- Maximum function length: 50 lines (excluding tests)
- Maximum cyclomatic complexity: 10

### Testing Standards
- Unit tests for all business logic
- Integration tests for data persistence
- Test file naming: `test_<module>.py`
- Minimum 80% code coverage (measured, not gamed)
- Tests must run in under 5 seconds total

### Error Handling
- Use specific exception types, not bare `except:`
- Provide actionable error messages with context
- Log errors with sufficient detail for debugging
- Never expose stack traces to end users in production

## Quality Gates

All code changes must pass these gates before merge:

1. **Tests Pass**: All tests green, no skipped tests without justification
2. **Type Check**: `mypy` passes with no errors
3. **Linting**: Code passes configured linters
4. **Coverage**: New code maintains or improves coverage percentage
5. **Review**: At least one peer review approval (if team size > 1)

## Governance

This constitution supersedes all other development practices and preferences.

**Amendment Process**:
- Amendments require documented rationale and impact analysis
- Version bumps follow semantic versioning:
  - MAJOR: Backward-incompatible principle changes or removals
  - MINOR: New principles or material expansions
  - PATCH: Clarifications, wording fixes, non-semantic changes
- All amendments must update dependent templates and documentation
- Migration plan required for breaking changes

**Compliance**:
- All PRs and code reviews must verify constitutional compliance
- Violations must be justified in writing or corrected
- Complexity additions require explicit justification against Principle II
- Refer to `CLAUDE.md` for AI agent development guidance

**Version**: 1.0.0 | **Ratified**: 2026-03-28 | **Last Amended**: 2026-03-28
