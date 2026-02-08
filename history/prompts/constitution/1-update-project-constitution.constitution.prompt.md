---
id: 1
title: Update Project Constitution
stage: constitution
date: 2026-01-22
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: K TECH
command: /sp.constitution
labels: [constitution, spec-driven-development, security]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```
/sp.constitution

Project: Hackathon II – Phase 2: Todo Full-Stack Web Application

Core principles:
- Spec-driven development (spec → plan → tasks → implementation)
- Security-first architecture (JWT-based authentication, user isolation)
- Separation of concerns (frontend, backend, database clearly scoped)
- Consistency across stack (shared auth model, unified API contracts)
- No manual coding (all code generated via Claude Code)

Key standards:
- All functionality must be derived strictly from specs
- Every API endpoint must be JWT-protected
- User data isolation enforced at every backend operation
- RESTful API design with correct HTTP methods and status codes
- Request and response validation required for all endpoints
- Frontend and backend must share the same JWT signing secret

Constraints:
- Frontend: Next.js 16+ using App Router only
- Backend: Python FastAPI only
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT-based)
- Spec workflow: Claude Code + SpecKit Plus
```

## Response snapshot

Updated the constitution file at `.specify/memory/constitution.md` with specific principles and requirements for the Todo Full-Stack Web Application project. The new constitution includes five core principles: Spec-Driven Development, Security-First Architecture, Separation of Concerns, Stack Consistency, and No Manual Coding. It also defines technology stack requirements and development workflow requirements as specified.

## Outcome

- ✅ Impact: Created/updated project constitution with 5 core principles and technology requirements
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with project-specific constitution
- 🔁 Next prompts: Continue with spec, plan, and task generation for the project
- 🧠 Reflection: Constitution now properly reflects the specific requirements for the full-stack web application project

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A