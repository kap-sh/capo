"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#Findings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.finding

Findings: TypeAlias = list["capo_bedrock_agentcore_control.types.finding.Finding"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Findings:
    import capo_bedrock_agentcore_control.types.finding

    out: Findings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock_agentcore_control.types.finding._deserialize_json(item))
    return out
