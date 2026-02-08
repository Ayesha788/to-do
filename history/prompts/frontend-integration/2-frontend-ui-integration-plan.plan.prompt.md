---
id: 2
title: frontend-ui-integration-plan
stage: plan
date_iso: 2026-02-04
model: claude-sonnet-4-5-20250929
feature: frontend-integration
branch: 001-frontend-integration
user: user
command: /sp.plan
labels: ["plan", "frontend", "integration", "nextjs", "authentication"]
links:
  spec: "specs/001-frontend-integration/spec.md"
  plan: "specs/001-frontend-integration/plan.md"
  ticket: null
  adr: null
  pr: null
files_yaml: |
  - specs/001-frontend-integration/plan.md
  - specs/001-frontend-integration/research.md
  - specs/001-frontend-integration/data-model.md
  - specs/001-frontend-integration/contracts/api-contract.yml
  - specs/001-frontend-integration/quickstart.md
tests_yaml: |
  - specs/001-frontend-integration/research.md
  - specs/001-frontend-integration/data-model.md
  - specs/001-frontend-integration/contracts/api-contract.yml
prompt_text: |
  Objective:
  Build a responsive, authenticated frontend using Next.js App Router that fully integrates with the secured FastAPI backend and supports all Todo task operations.

  Step-by-step plan:

  1. Frontend Project Structure
     - Initialize Next.js 16+ project using App Router
     - Define route groups for:
       - Authentication pages
       - Protected task pages
     - Establish layout structure for authenticated vs unauthenticated views

  2. Authentication Flow Integration
     - Integrate Better Auth into the frontend
     - Implement signup and signin UI flows
     - Ensure authenticated session persists across page reloads
     - Protect routes by redirecting unauthenticated users

  3. API Client Setup
     - Create centralized API client for backend communication
     - Automatically attach JWT token to Authorization headers
     - Handle 401 Unauthorized responses globally
     - Ensure API calls match backend endpoint contracts exactly

  4. Task UI Implementation
     - Build task list view for authenticated users
     - Implement create task form with validation
     - Implement edit and delete task actions
     - Implement toggle completion interaction
     - Reflect backend state changes immediately in UI

  5. State Management
     - Manage task state at page or component level
     - Sync UI state with API responses
     - Handle loading, success, and error states clearly

  6. Responsive Design
     - Ensure layouts adapt to mobile, tablet, and desktop
     - Maintain usability across screen sizes
     - Avoid desktop-only UI assumptions

  7. Error Handling & UX Safety
     - Display user-friendly error messages
     - Prevent UI crashes from failed API calls
     - Handle empty task states gracefully

  8. Verification & Validation
     - Confirm all CRUD operations work end-to-end
     - Verify auth-protected routes cannot be accessed anonymously
     - Validate UI behavior across browsers and devices

  Deliverables:
  - Fully functional frontend application
  - Secure integration with authenticated backend APIs
  - Responsive, usable task management UI
  - Cl
response_text: |
  Successfully created the implementation plan for the Frontend UI & Full Integration feature. The plan includes:

  1. Complete technical context with technologies, dependencies, and constraints
  2. Constitution check ensuring compliance with project requirements
  3. Detailed project structure with Next.js App Router organization
  4. Research document covering architectural decisions
  5. Data model for frontend-specific entities
  6. API contract (OpenAPI spec) for frontend-backend integration
  7. Quickstart guide for implementation and deployment

  The plan addresses all requirements from the original objective:
  - Next.js App Router structure with route groups for auth/protected pages
  - Better Auth integration for authentication flows
  - Centralized API client with JWT handling
  - Complete task management UI implementation
  - State management and responsive design considerations
  - Error handling and verification steps

  All deliverables are in place and the plan is ready for the task breakdown phase (/sp.tasks).
outcome:
evaluation:
---

# Implementation Plan: Frontend UI & Full Integration

**Branch**: `001-frontend-integration` | **Date**: 2026-02-04 | **Spec**: [link](spec.md)
**Input**: Feature specification from `/specs/001-frontend-integration/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a responsive, authenticated frontend using Next.js App Router that fully integrates with the secured FastAPI backend. The solution includes Better Auth integration for user authentication, comprehensive task management UI, and secure API communication with JWT token handling. The implementation follows the security-first architecture with user data isolation and follows the separation of concerns principle between frontend and backend layers.

## Technical Context

**Language/Version**: TypeScript/JavaScript for Next.js 16+ (App Router)
**Primary Dependencies**: Next.js 16+, Better Auth, React 18+, Tailwind CSS, Axios/Fetch API
**Storage**: Browser localStorage/sessionStorage for JWT tokens, API for task data
**Testing**: Jest, React Testing Library, Cypress (for end-to-end)
**Target Platform**: Web browsers (Chrome, Firefox, Safari, Edge)
**Project Type**: Web (frontend + backend integration)
**Performance Goals**: Page load times under 3 seconds, API responses under 2 seconds, 60fps UI interactions
**Constraints**: Responsive design for 320px to 1920px screen widths, <200ms UI response times, secure JWT handling
**Scale/Scope**: Support for 10,000+ concurrent users, task management for individual users

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Spec-driven development: Following from feature spec in `/specs/001-frontend-integration/spec.md`
- [x] Security-first architecture: JWT authentication with Better Auth, user data isolation via backend
- [x] Separation of concerns: Frontend (Next.js) communicates with backend (FastAPI) via API contracts
- [x] Stack consistency: Using Next.js 16+ with App Router as required
- [x] No manual coding: Following Claude Code agentic development workflow

## Project Structure

### Documentation (this feature)

```text
specs/001-frontend-integration/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
app/
├── layout.tsx                    # Root layout with authentication context
├── page.tsx                      # Home page (public)
├── (auth)/                       # Authentication group
│   ├── layout.tsx               # Auth layout wrapper
│   ├── sign-in/page.tsx         # Sign in page
│   └── sign-up/page.tsx         # Sign up page
├── dashboard/                   # Protected routes group
│   ├── layout.tsx               # Dashboard layout with nav
│   ├── page.tsx                 # Task dashboard
│   └── tasks/
│       ├── page.tsx             # Task list page
│       └── [id]/page.tsx        # Individual task page
├── globals.css                  # Global styles
├── providers/                   # Context providers (auth, tasks)
│   └── auth-provider.tsx        # Authentication context provider
├── components/                  # Reusable UI components
│   ├── ui/                      # Base UI components
│   │   ├── button.tsx
│   │   ├── input.tsx
│   │   └── card.tsx
│   ├── auth/                    # Authentication components
│   │   ├── sign-in-form.tsx
│   │   └── sign-up-form.tsx
│   └── tasks/                   # Task management components
│       ├── task-list.tsx
│       ├── task-item.tsx
│       └── task-form.tsx
├── lib/                         # Utility functions
│   ├── auth.ts                  # Authentication utilities
│   ├── api.ts                   # API client with JWT handling
│   └── types.ts                 # TypeScript type definitions
├── hooks/                       # Custom React hooks
│   ├── use-auth.ts              # Authentication hook
│   └── use-tasks.ts             # Task management hook
└── middleware.ts                # Route protection middleware

pages/api/
└── auth/                        # Better Auth API routes (if needed)
    └── [...auth].ts

public/
└── favicon.ico
```

**Structure Decision**: Selected web application structure with Next.js App Router for the frontend, following the requirements for Next.js 16+ and proper route organization with protected routes for authenticated users.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Multiple route groups | Required for proper authentication flow separation | Single route structure would mix public and private content |
| Context providers | Required for global authentication state management | Prop drilling would be inefficient across many components |