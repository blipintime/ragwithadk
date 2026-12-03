# ADK File-Driven Demo Agent

A simple demo agent built with **Google Agent Development Kit (ADK)** demonstrating:

- **Declarative config (`my_agent/agent.yaml`)**: Model and environment settings.
- **Persona & rules (`my_agent/AGENTS.md`)**: Core operating instructions loaded into the agent prompt.
- **Self-improving memory (`my_agent/memory/learnings.md`)**: Patterns learned during execution and persisted to Markdown.
- **Modular skills (`my_agent/skills/*/SKILL.md`)**: Progressive-disclosure skills (`pr-review`, `security-scan`) loaded via ADK's `SkillToolset`.
- **Workspace tools**: File I/O and command execution via ADK's `EnvironmentToolset` (`LocalEnvironment`).

## Setup

1. Copy the example env file and add your Gemini API key:
   ```bash
   cp my_agent/.env.example my_agent/.env
   ```
   Edit `my_agent/.env` and set `GOOGLE_API_KEY`.

2. Run the agent in the ADK CLI or Web UI:
   ```bash
   # Interactive CLI
   .venv/bin/adk run my_agent

   # Local Web UI
   .venv/bin/adk web .
   ```
