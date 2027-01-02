"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#AgentSkillsRepositoryProvider``."""

from typing import Literal, TypeAlias, cast

"""<p>The repository provider of a skill source. <code>GITHUB</code> covers GitHub.com, GitHub Enterprise Cloud with data residency (<code>*.ghe.com</code>), and GitHub Enterprise Server hosts that are reachable from the internet.</p>"""
AgentSkillsRepositoryProvider: TypeAlias = Literal["GITHUB",]


# --- restJson1 ser/de ---
def _serialize_json(value: AgentSkillsRepositoryProvider) -> str:
    return value


def _deserialize_json(data: str) -> AgentSkillsRepositoryProvider:
    return cast(AgentSkillsRepositoryProvider, data)
