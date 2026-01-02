<!--
Sync Impact Report:
- Version change: [UNVERSIONED] → 1.0.0
- Rationale: Initial constitution ratification for AI-Native Todo Application
- Added sections: All principles, 5 phase specifications, global constraints, success criteria
- Modified principles: N/A (initial creation)
- Removed sections: N/A (initial creation)
- Templates reviewed:
  - ✅ .specify/templates/plan-template.md - Constitution Check section exists, no changes needed
  - ✅ .specify/templates/spec-template.md - Already prioritizes independent user stories, no changes needed
  - ✅ .specify/templates/tasks-template.md - Already supports phase-based and user-story based organization, no changes needed
  - ✅ .specify/templates/commands/*.md - No agent-specific hardcoded references found
- Follow-up TODOs: None
-->

# AI-Native Todo Application Constitution

## Core Principles

### Correctness First

All functionality MUST strictly follow defined requirements with deterministic behavior. No assumptions, no shortcuts - every feature MUST work exactly as specified. Tests MUST validate complete behavior, including edge cases and error paths.

**Rationale**: Without correctness, features cannot be trusted. Deterministic behavior is essential for debugging, testing, and user confidence. Ambiguity leads to bugs that cascade across phases.

### Incremental Evolution

Each phase MUST extend the previous phase without breaking logic or contracts. Phase upgrades MUST be additive or carefully migratory, never destructive without explicit migration strategy. Architecture MUST anticipate future phases without over-engineering early.

**Rationale**: Phased development requires clean evolution. Breaking changes destroy the foundation that later phases depend on. This principle ensures each phase remains runnable, testable, and valuable in isolation.

### Simplicity Before Scale

Early phases MUST prioritize readability and simplicity over abstraction. Avoid premature optimization, unnecessary design patterns, or enterprise-scale patterns that don't solve current problems. Complexity MUST be justified by concrete needs, not speculative future requirements.

**Rationale**: Complexity creates maintenance burden and makes evolution difficult. Simple code is easier to understand, test, and extend. Add complexity only when problems emerge that require it.

### Separation of Concerns

Data models, business logic, interfaces, and infrastructure MUST be cleanly separated. Each layer MUST have a single responsibility and clear boundaries. Cross-cutting concerns (logging, validation, error handling) MUST be handled consistently across layers.

**Rationale**: Clean separation enables testing, evolution, and reusability. When concerns are mixed, changes to one area ripple unpredictably. This principle is critical for the CLI → Web → AI evolution path.

### AI-Native Design

Architecture MUST anticipate AI interaction without allowing AI to bypass core logic. AI acts as an assistant, not an authority. All AI actions MUST map to real operations through proper interfaces. No hallucinated state changes, no silent destructive actions.

**Rationale**: AI introduces nondeterminism and potential risks. If AI can bypass business rules, the system becomes unpredictable. This principle ensures AI augments rather than undermines correctness.

### Reproducibility

Every phase MUST be runnable, understandable, and testable in isolation. Dependencies MUST be explicit and versioned. Setup and teardown MUST be straightforward. Documentation MUST enable others to reproduce the exact same behavior.

**Rationale**: Reproducibility is essential for collaboration, debugging, and confidence. If a phase cannot be reproduced, it cannot be trusted or evolved. This principle supports learning and team growth.

## Development Phases

### Phase I - In-Memory Python Console App

**Technology Stack**: Python, Claude Code, Spec-Kit Plus

**Standards**:
- Use only in-memory data structures (lists, dicts, classes)
- No databases, files, or persistence
- Single-process, synchronous execution
- Clear command-based console interface

**Required Features**:
- Add todo
- List todos
- Update todo
- Delete todo
- Mark todo as complete
- Help command for usage guidance

**Design Rules**:
- Separate Todo data model, business logic, console input/output
- No unnecessary abstractions
- Defensive error handling for invalid input

**Constraints**:
- No web frameworks
- No external services
- No background threads
- MUST run via `python main.py`

**Success Criteria**:
- App runs reliably in memory
- Commands behave predictably
- Code is beginner-readable and extensible

### Phase II - Full-Stack Web Application

**Technology Stack**: Next.js, FastAPI, SQLModel, Neon DB

**Standards**:
- Backend logic MUST mirror Phase I behavior
- Database schema MUST reflect earlier in-memory models
- RESTful API with clear contracts

**Required Features**:
- CRUD operations via API
- Web UI for managing todos
- API error handling and validation

**Design Rules**:
- Backend is the source of truth
- Frontend contains no business logic
- Database migrations MUST be explicit

**Constraints**:
- No breaking changes to core Todo logic
- Authentication optional unless specified

**Success Criteria**:
- Web app fully replaces console UI
- Data persists correctly
- API behavior matches Phase I logic

### Phase III - AI-Powered Todo Chatbot

**Technology Stack**: OpenAI ChatKit, Agents SDK, Official MCP SDK

**Standards**:
- AI acts as an assistant, not an authority
- All AI actions MUST map to real Todo operations
- No hallucinated state changes

**Required Features**:
- Natural language todo creation
- Natural language updates and queries
- Clarification before ambiguous actions

**Design Rules**:
- AI never directly mutates state
- Core logic remains deterministic
- AI MUST explain intent when needed

**Constraints**:
- No bypassing API or business rules
- No silent destructive actions

**Success Criteria**:
- AI correctly manages todos
- System remains predictable and safe
- Human-readable explanations provided

### Phase IV - Local Kubernetes Deployment

**Technology Stack**: Docker, Minikube, Helm, kubectl-ai, kagent

**Standards**:
- All services containerized
- Local-only Kubernetes deployment
- Configurable via Helm values

**Required Features**:
- Backend service deployment
- Frontend service deployment
- AI service as separate pod

**Design Rules**:
- Services MUST be stateless where possible
- Environment variables for configuration
- Logs MUST be accessible via kubectl

**Constraints**:
- No cloud dependencies
- No managed Kubernetes services

**Success Criteria**:
- Entire system runs locally on Kubernetes
- Pods communicate correctly
- Easy teardown and redeploy

### Phase V - Advanced Cloud Deployment

**Technology Stack**: Kafka, Dapr, DigitalOcean DOKS

**Standards**:
- Event-driven architecture
- Cloud-native scalability
- Observability considered by design

**Required Features**:
- Todo events via Kafka
- Service communication via Dapr
- Kubernetes deployment on DOKS

**Design Rules**:
- Avoid vendor lock-in
- Stateless services preferred
- Explicit infrastructure configuration

**Constraints**:
- No hardcoded cloud credentials
- Secure secret management required

**Success Criteria**:
- Production-ready deployment
- Scalable and observable system
- AI, API, and UI function reliably at scale

## Global Constraints

- No breaking changes without migration strategy
- Avoid over-engineering
- Code MUST be readable, documented, and maintainable
- Each phase MUST include a clear README

## Development Workflow

### Development Rules

1. **Clarify and plan first** - Keep business understanding separate from technical plan and carefully architect and implement.

2. **Do not invent APIs, data, or contracts** - Ask targeted clarifiers if missing.

3. **Never hardcode secrets or tokens** - Use `.env` and docs.

4. **Prefer the smallest viable diff** - Do not refactor unrelated code.

5. **Cite existing code with code references** - Use format `start:end:path`. Propose new code in fenced blocks.

6. **Keep reasoning private** - Output only decisions, artifacts, and justifications.

### Execution Contract for Every Request

1. Confirm surface and success criteria (one sentence).
2. List constraints, invariants, non-goals.
3. Produce the artifact with acceptance checks inlined (checkboxes or tests where applicable).
4. Add follow-ups and risks (max 3 bullets).
5. Create PHR in appropriate subdirectory under `history/prompts/`.
6. If plan/tasks identified decisions that meet significance, surface ADR suggestion.

### Minimum Acceptance Criteria

- Clear, testable acceptance criteria included
- Explicit error paths and constraints stated
- Smallest viable change; no unrelated edits
- Code references to modified/inspected files where relevant

## Architecture Guidelines

For planning tasks, generate detailed architectural plans addressing:

1. **Scope and Dependencies**: In Scope, Out of Scope, External Dependencies
2. **Key Decisions and Rationale**: Options Considered, Trade-offs, Rationale, Principles
3. **Interfaces and API Contracts**: Public APIs, Inputs/Outputs, Errors, Versioning
4. **Non-Functional Requirements**: Performance, Reliability, Security, Cost
5. **Data Management and Migration**: Source of Truth, Schema Evolution, Migration and Rollback
6. **Operational Readiness**: Observability, Alerting, Runbooks, Deployment
7. **Risk Analysis and Mitigation**: Top 3 Risks, blast radius, kill switches
8. **Evaluation and Validation**: Definition of Done, Output Validation
9. **Architecture Decision Record (ADR)**: Create ADRs for significant decisions

## Code Standards

See this constitution for code quality, testing, performance, security, and architecture principles.

## Governance

This constitution supersedes all other development practices. All feature specs, plans, and tasks MUST align with these principles. Deviations MUST be justified and documented.

### Amendment Procedure

1. Propose amendment with rationale and impact assessment
2. Review against all 6 Core Principles for consistency
3. Document version bump according to semantic versioning:
   - MAJOR: Backward incompatible governance/principle removals or redefinitions
   - MINOR: New principle/section added or materially expanded guidance
   - PATCH: Clarifications, wording, typo fixes, non-semantic refinements
4. Update affected templates and documentation
5. Record amendment in Sync Impact Report

### Compliance Review

- All PRs MUST verify compliance with relevant principles
- Complexity violations MUST be explicitly justified
- Phase transitions MUST validate backward compatibility
- Use `CLAUDE.md` for runtime development guidance

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03
