"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessSkills``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_skill

HarnessSkills: TypeAlias = list[
    "capo_bedrock_agentcore.types.harness_skill.HarnessSkill"
]


# --- restJson1 ser/de ---
def serialize_json(value: HarnessSkills) -> list:
    import capo_bedrock_agentcore.types.harness_skill

    out: list = []
    for item in value:
        out.append(capo_bedrock_agentcore.types.harness_skill.serialize_json(item))
    return out
