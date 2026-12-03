"""File-driven ADK demo agent with skills, persistent memory, and environment tools."""

from pathlib import Path
import yaml

from google.adk.agents import LlmAgent
from google.adk.environment import LocalEnvironment
from google.adk.skills import load_skills_from_dir
from google.adk.tools.environment import EnvironmentToolset
from google.adk.tools.skill_toolset import SkillToolset

AGENT_DIR = Path(__file__).resolve().parent


def _load_config() -> dict:
  """Load environment and agent configuration from agent.yaml."""
  config_path = AGENT_DIR / "agent.yaml"
  with config_path.open("r", encoding="utf-8") as f:
    return yaml.safe_load(f) or {}


def _read_text(path: Path) -> str:
  """Read a markdown file if it exists, returning an empty string otherwise."""
  return path.read_text(encoding="utf-8").strip() if path.is_file() else ""


def _build_instruction(config: dict) -> str:
  """Compose the system instruction from AGENTS.md and memory/learnings.md."""
  env_cfg = config.get("environment", {})
  persona = _read_text(AGENT_DIR / "AGENTS.md")
  learnings_path = AGENT_DIR / env_cfg.get("learnings_file", "memory/learnings.md")
  learnings = _read_text(learnings_path)

  sections = [persona]
  if learnings:
    sections.append(f"## Current Memory ({learnings_path.name})\n\n{learnings}")
  return "\n\n---\n\n".join(filter(None, sections))


_config = _load_config()
_env_cfg = _config.get("environment", {})

_working_dir = (AGENT_DIR / _env_cfg.get("working_dir", ".")).resolve()
_skills_dir = (AGENT_DIR / _env_cfg.get("skills_dir", "skills")).resolve()

_skills = load_skills_from_dir(_skills_dir) if _skills_dir.is_dir() else []

root_agent = LlmAgent(
    name=_config.get("name", "my_agent"),
    model=_config.get("model", "gemini-3.5-flash-lite"),
    description=_config.get("description", "File-driven ADK demo agent."),
    instruction=_build_instruction(_config),
    tools=[
        SkillToolset(skills=_skills),
        EnvironmentToolset(
            environment=LocalEnvironment(working_dir=_working_dir),
            max_output_chars=_env_cfg.get("max_output_chars", 20000),
        ),
    ],
)
