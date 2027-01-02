"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdateGatewayRuleRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.actions
    import capo_bedrock_agentcore_control.types.conditions
    import capo_bedrock_agentcore_control.types.gateway_identifier
    import capo_bedrock_agentcore_control.types.gateway_rule_description
    import capo_bedrock_agentcore_control.types.gateway_rule_id
    import capo_bedrock_agentcore_control.types.gateway_rule_priority


class UpdateGatewayRuleRequest(TypedDict, closed=True):
    gateway_identifier: (
        "capo_bedrock_agentcore_control.types.gateway_identifier.GatewayIdentifier"
    )
    """<p>The identifier of the gateway containing the rule.</p>"""
    rule_id: "capo_bedrock_agentcore_control.types.gateway_rule_id.GatewayRuleId"
    """<p>The unique identifier of the rule to update.</p>"""
    priority: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_rule_priority.GatewayRulePriority"
    ]
    """<p>The updated priority of the rule.</p>"""
    conditions: NotRequired[
        "capo_bedrock_agentcore_control.types.conditions.Conditions"
    ]
    """<p>The updated conditions for the rule.</p>"""
    actions: NotRequired["capo_bedrock_agentcore_control.types.actions.Actions"]
    """<p>The updated actions for the rule.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_rule_description.GatewayRuleDescription"
    ]
    """<p>The updated description of the rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateGatewayRuleRequest) -> dict:
    out: dict = {}
    if "priority" in value:
        out["priority"] = value["priority"]
    if "conditions" in value:
        import capo_bedrock_agentcore_control.types.conditions

        out["conditions"] = (
            capo_bedrock_agentcore_control.types.conditions._serialize_json(
                value["conditions"]
            )
        )
    if "actions" in value:
        import capo_bedrock_agentcore_control.types.actions

        out["actions"] = capo_bedrock_agentcore_control.types.actions._serialize_json(
            value["actions"]
        )
    if "description" in value:
        out["description"] = value["description"]
    return out


def _redact_sensitive(value: UpdateGatewayRuleRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "actions" in value:
        import capo_bedrock_agentcore_control.types.actions

        out["actions"] = capo_bedrock_agentcore_control.types.actions._redact_sensitive(
            value["actions"]
        )
    return out
