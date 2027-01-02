"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GatewayRules``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.gateway_rule_detail

GatewayRules: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.gateway_rule_detail.GatewayRuleDetail"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GatewayRules:
    import capo_bedrock_agentcore_control.types.gateway_rule_detail

    out: GatewayRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.gateway_rule_detail._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: GatewayRules) -> list[Any]:
    import capo_bedrock_agentcore_control.types.gateway_rule_detail

    return [
        capo_bedrock_agentcore_control.types.gateway_rule_detail._redact_sensitive(item)
        for item in value
    ]
