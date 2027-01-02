"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TargetSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.target_summary

TargetSummaries: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.target_summary.TargetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TargetSummaries:
    import capo_bedrock_agentcore_control.types.target_summary

    out: TargetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.target_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: TargetSummaries) -> list[Any]:
    import capo_bedrock_agentcore_control.types.target_summary

    return [
        capo_bedrock_agentcore_control.types.target_summary._redact_sensitive(item)
        for item in value
    ]
