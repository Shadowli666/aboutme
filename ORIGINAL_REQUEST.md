# Original User Request

## Initial Request — 2026-06-27T14:09:19-04:00

Find and compile remote job offers (Global/LatAm) for a Mid-level to Junior Backend Developer (PHP/Laravel/Python) matching the profile defined in the user's CV at `/home/akira/Proyectos/aboutme/cv/Luis_Moreno_ES.yaml`. Generate a comprehensive report summarizing these opportunities and application recommendations.

Working directory: /home/akira/Proyectos/aboutme
Integrity mode: development

## Requirements

### R1. Candidate Profile Analysis
Analyze the candidate's CV at `/home/akira/Proyectos/aboutme/cv/Luis_Moreno_ES.yaml` (English version also available in the same directory as `Luis_Moreno_EN.yaml`) to extract key technical skills (Laravel 13, PHP 8.4, Livewire 4, Alpine.js, Tailwind CSS 4, MySQL, Python, Docker) and career goals.

### R2. Job Market Search
Perform active web searches (using LinkedIn, WeWorkRemotely, RemoteOK, indeed, and other remote job boards) to find at least 5 relevant and open remote job postings for Mid-level or Junior developer positions matching this profile.

### R3. Detailed Opportunities Report
Generate a markdown file at `/home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md` containing:
- A brief profile summary (matching strengths).
- A list of at least 5 matching remote job offers (specifically mid-level to junior).
- For each offer, include:
  - Job title and Company name
  - Direct URL to the job posting
  - Key technical requirements matching/missing from the candidate's profile
  - A Match Score (0-100%) with justification
  - A tailored recommendations or application strategy (e.g. what highlights to emphasize in the application).

## Acceptance Criteria

### Content and Deliverables
- [ ] The file `/home/akira/Proyectos/aboutme/ofertas/teamwork-preview.md` is successfully created and contains a valid Markdown structure.
- [ ] The report details at least 5 active and distinct remote job opportunities for Mid-level to Junior positions.
- [ ] Each job listing includes a clickable HTTP/HTTPS link to the job posting.
- [ ] Each job listing includes a match score (0-100%) and a structured explanation of how the candidate's profile fits.

### Verification
- [ ] Run a simple verification script or check to ensure that the file `ofertas/teamwork-preview.md` exists, is non-empty, and contains at least 5 instances of link formats (e.g. `[Job Posting](http...)` or similar URLs).
