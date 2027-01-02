"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GatewaySummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.gateway_summary

GatewaySummaries: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.gateway_summary.GatewaySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GatewaySummaries:
    import capo_bedrock_agentcore_control.types.gateway_summary

    out: GatewaySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.gateway_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: GatewaySummaries) -> list[Any]:
    import capo_bedrock_agentcore_control.types.gateway_summary

    return [
        capo_bedrock_agentcore_control.types.gateway_summary._redact_sensitive(item)
        for item in value
    ]
