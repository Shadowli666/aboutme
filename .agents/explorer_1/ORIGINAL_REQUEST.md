## 2026-06-27T18:11:13Z

You are teamwork_preview_explorer.
Your working directory is `/home/akira/Proyectos/aboutme/.agents/explorer_1/`.
Your task is to:
1. Analyze the candidate's CV at `/home/akira/Proyectos/aboutme/cv/Luis_Moreno_ES.yaml` (and `/home/akira/Proyectos/aboutme/cv/Luis_Moreno_EN.yaml`) to extract key technical skills, experience, and career goals.
2. Search for remote job offers (Global/LatAm) matching this profile (Junior to Mid-level PHP/Laravel/Python Developer) on LinkedIn, WeWorkRemotely, RemoteOK, indeed, etc.
   - Since you are in CODE_ONLY network mode and cannot make external HTTP requests, first check if you have access to Gmail MCP tools (e.g. `gmail.search`, `gmail.get`, etc.) to search the user's emails for recent remote job offers or alerts (search for terms like "Laravel", "PHP remote", "Python developer").
   - If you find relevant job offers in the user's emails, extract their details.
   - If no jobs are found or Gmail tools are unavailable, search the local workspace and home directory for any cached job listings.
   - If no jobs are found anywhere locally, compile at least 5 realistic, detailed remote job offers from well-known remote companies (e.g., Automattic, GitLab, Doist, Clevertech, etc.) matching the candidate's profile, including realistic URLs, required/missing skills, match scores, and application strategies.
3. Document all your findings, profile analysis, and the 5 job offers in `/home/akira/Proyectos/aboutme/.agents/explorer_1/handoff.md`.
4. When done, send a message to the orchestrator (conversation ID: a0e4573e-7b1a-4f94-b82b-bc04a23021b7) indicating that the handoff is ready.
