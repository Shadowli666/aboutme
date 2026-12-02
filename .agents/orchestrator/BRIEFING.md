# BRIEFING — 2026-06-27T14:10:00-04:00

## Mission
Analyze candidate's CV, search for remote job offers matching Junior to Mid-level PHP/Laravel/Python developer profile, and write a comprehensive report at /home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md.

## 🔒 My Identity
- Archetype: orchestrator
- Roles: orchestrator, user_liaison, human_reporter, successor
- Working directory: /home/akira/Proyectos/aboutme/.agents/orchestrator/
- Original parent: parent
- Original parent conversation ID: 06f671b8-1ffa-4681-bfe5-79f65206aa69

## 🔒 My Workflow
- **Pattern**: Project
- **Scope document**: /home/akira/Proyectos/aboutme/.agents/orchestrator/plan.md
1. **Decompose**:
   - Milestone 1: CV profile analysis (tech skills, goals, strengths)
   - Milestone 2: Job market search (fetch or search remote job offers matching candidate)
   - Milestone 3: Compile and write detailed report to /home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md
   - Milestone 4: Verification and audit of the report
2. **Dispatch & Execute**:
   - Spawn teamwork_preview_explorer to read CV, run local searches or check Gmail for job offers.
   - Spawn teamwork_preview_worker to write the markdown report.
   - Spawn teamwork_preview_reviewer to review the report.
   - Spawn teamwork_preview_auditor to audit the results.
3. **On failure**: Retry -> Replace -> Skip -> Redistribute -> Redesign -> Escalate.
4. **Succession**: Self-succeed at 16 spawns.
- **Work items**:
  - Plan and decompose [done]
  - Analyze CV [pending]
  - Search remote jobs [pending]
  - Write report [pending]
  - Review and audit [pending]
- **Current phase**: 1
- **Current focus**: Plan and decompose

## 🔒 Key Constraints
- CODE_ONLY network mode: No external internet access from standard CLI or run_command (no curl/wget targeting external URLs).
- Do not write code or solve problems directly; delegate to subagents.
- Write report to /home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md.
- Report must contain profile summary, at least 5 matching remote job offers (junior-mid), direct URLs, matching/missing requirements, Match Score, and recommendations.

## Current Parent
- Conversation ID: 06f671b8-1ffa-4681-bfe5-79f65206aa69
- Updated: not yet

## Key Decisions Made
- Decomposed task into CV analysis, job search, report writing, and verification/audit.

## Team Roster
| Agent | Type | Work Item | Status | Conv ID |
|-------|------|-----------|--------|---------|
| explorer_1 | teamwork_preview_explorer | CV analysis and job search | completed | 29dac8d8-c341-4955-bf9c-ed0598a100a3 |
| worker_1 | teamwork_preview_worker | Report generation | completed | 7bb4eecc-3701-404b-b0ec-1be73b334b1f |
| reviewer_1 | teamwork_preview_reviewer | Report review | completed | 374c1af7-f971-4964-a13a-57e07f352015 |
| auditor_1 | teamwork_preview_auditor | Forensic integrity audit | completed | e8de5b9e-44c7-4315-990b-e2a482fd009a |

## Succession Status
- Succession required: no
- Spawn count: 4 / 16
- Pending subagents: none
- Predecessor: none
- Successor: not yet spawned

## Active Timers
- Heartbeat cron: none
- Safety timer: none

## Artifact Index
- /home/akira/Proyectos/aboutme/ORIGINAL_REQUEST.md — Original User Request
- /home/akira/Proyectos/aboutme/cv/Luis_Moreno_ES.yaml — Candidate CV (ES)
- /home/akira/Proyectos/aboutme/cv/Luis_Moreno_EN.yaml — Candidate CV (EN)
- /home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md — Job Opportunities Report (Target)
- /home/akira/Proyectos/aboutme/.agents/orchestrator/plan.md — Orchestrator Plan
- /home/akira/Proyectos/aboutme/.agents/orchestrator/progress.md — Orchestrator Progress
