# Research: Python Console Todo App (Phase I)

**Feature**: 001-python-console-todo
**Date**: 2026-02-08
**Purpose**: Document technical decisions and research findings for Phase I implementation

## Overview

Phase I requires a simple, self-contained Python console application with no external dependencies. All technical choices prioritize simplicity and alignment with constitutional Phase I requirements.

## Key Technical Decisions

### Decision 1: Python Version

**Chosen**: Python 3.13+

**Rationale**:
- Constitution mandates Python for Phase I
- Python 3.13+ provides modern type hinting support
- Standard library is mature and feature-complete for console applications
- Cross-platform compatibility without additional tooling

**Alternatives Considered**:
- Python 3.11/3.12: Would work but 3.13+ ensures latest features
- Other languages: Rejected per constitutional Phase I requirement

### Decision 2: Data Storage

**Chosen**: In-memory Python list

**Rationale**:
- Phase I explicitly excludes persistence (deferred to Phase II)
- Python list provides O(1) append, O(n) search by ID
- Simple, no serialization/deserialization overhead
- Aligns with "simplest viable implementation" principle

**Alternatives Considered**:
- Dictionary (ID → Todo): Would provide O(1) lookup but list is simpler for iteration
- File storage: Explicitly out of scope for Phase I
- Database: Deferred to Phase II per constitution

### Decision 3: Project Structure

**Chosen**: Modular architecture (models, services, ui)

**Rationale**:
- Separation of concerns enables easier Phase II migration
- Models layer can be reused when adding persistence
- Services layer isolates business logic from UI
- UI layer can be replaced with web interface in Phase II

**Alternatives Considered**:
- Single-file script: Too monolithic, harder to extend in Phase II
- Over-engineered patterns (repository, dependency injection): Premature for Phase I

### Decision 4: ID Generation

**Chosen**: Sequential integers starting from 1

**Rationale**:
- Simple to implement (track counter, increment on add)
- User-friendly for console input (easy to type)
- Sufficient for single-user, in-memory application
- No collision risk in Phase I scope

**Alternatives Considered**:
- UUIDs: Overkill for Phase I, harder for users to type
- Hash-based IDs: Unnecessary complexity

### Decision 5: Error Handling

**Chosen**: Graceful error messages with input re-prompting

**Rationale**:
- Spec requires clear error messages (FR-009, FR-010)
- Console apps should not crash on invalid input
- Re-prompting improves user experience

**Alternatives Considered**:
- Exception-based flow control: Would work but message-based approach is clearer
- Silent failures: Violates spec requirements

### Decision 6: Menu Interface

**Chosen**: Numbered menu with input validation

**Rationale**:
- Standard console UI pattern (familiar to users)
- Easy to implement with simple input loop
- Extensible for Phase II if needed

**Alternatives Considered**:
- Command-line arguments: Less interactive, harder for multi-operation sessions
- Natural language parsing: Deferred to Phase III (AI integration)

### Decision 7: Testing Approach

**Chosen**: Manual console testing (no automated tests in Phase I)

**Rationale**:
- Spec does not require automated tests for Phase I
- Manual testing sufficient for 5 simple operations
- Automated testing can be added in Phase II if needed

**Alternatives Considered**:
- pytest with mocking: Would be good practice but not required for Phase I
- Integration tests: Deferred to Phase II

## Technology Stack Summary

| Component | Technology | Justification |
|-----------|------------|---------------|
| Language | Python 3.13+ | Constitutional requirement, modern features |
| Storage | In-memory list | Phase I scope, simplest viable approach |
| Dependencies | None (stdlib only) | Reduces complexity, aligns with Phase I goals |
| UI | Console menu | Standard pattern, user-friendly |
| Testing | Manual | Sufficient for Phase I scope |
| Project Tool | uv | Modern Python project management |

## Best Practices Applied

1. **Type Hints**: Use Python type annotations for clarity
2. **Dataclasses**: Use `@dataclass` for Todo model (clean, built-in)
3. **Input Validation**: Validate all user inputs before processing
4. **Error Messages**: Clear, actionable error messages
5. **Code Organization**: Modular structure for future extensibility
6. **Naming Conventions**: PEP 8 compliant naming

## Phase II Migration Considerations

While Phase I is intentionally simple, the architecture supports Phase II evolution:

- **Models**: Todo dataclass can be converted to SQLModel
- **Services**: Business logic can be adapted to work with database
- **UI**: Console UI can be replaced with FastAPI endpoints
- **IDs**: Sequential integers can be replaced with database auto-increment

## Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Data loss on exit | High (expected) | Document clearly in quickstart.md |
| ID collision after restart | Low | IDs reset to 1 on restart (acceptable for Phase I) |
| Performance with 100+ todos | Low | Python list handles this easily |
| User input errors | Medium | Comprehensive input validation |

## Open Questions

None. All technical decisions resolved for Phase I scope.
