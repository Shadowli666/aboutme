# Project: Job Search and Report Compiler

## Architecture
- Input: /home/akira/Proyectos/aboutme/cv/Luis_Moreno_ES.yaml and /home/akira/Proyectos/aboutme/cv/Luis_Moreno_EN.yaml
- Processing: Subagents analyze candidate profile, search remote job boards, match jobs, calculate scores, and generate recommendations.
- Output: /home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md
- Verification: Check that the output exists, contains at least 5 jobs, and has valid links and match scores.

## Milestones
| # | Name | Scope | Dependencies | Status |
|---|------|-------|-------------|--------|
| 1 | Profile Analysis | Analyze candidate CV to extract technical skills and career goals | None | DONE |
| 2 | Job Board Search | Find 5 open remote job offers matching Junior to Mid-level PHP/Laravel/Python Developer | M1 | DONE |
| 3 | Report Generation | Create ofertas/teamwork-preview.md with matching opportunities and application strategies | M2 | DONE |
| 4 | Verification & Audit | Validate report structure, links, match scores, and formatting | M3 | DONE |

## Interface Contracts
- Output format must be valid Markdown, with at least 5 instances of clickable links to job postings, match scores (0-100%) with justifications, and recommendations.
