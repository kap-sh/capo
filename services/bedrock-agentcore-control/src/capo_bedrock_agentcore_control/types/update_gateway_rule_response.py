"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdateGatewayRuleResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.actions
    import capo_bedrock_agentcore_control.types.conditions
    import capo_bedrock_agentcore_control.types.date_timestamp
    import capo_bedrock_agentcore_control.types.gateway_arn
    import capo_bedrock_agentcore_control.types.gateway_rule_description
    import capo_bedrock_agentcore_control.types.gateway_rule_id
    import capo_bedrock_agentcore_control.types.gateway_rule_priority
    import capo_bedrock_agentcore_control.types.gateway_rule_status
    import capo_bedrock_agentcore_control.types.system_managed_block


class UpdateGatewayRuleResponse(TypedDict, closed=True):
    rule_id: "capo_bedrock_agentcore_control.types.gateway_rule_id.GatewayRuleId"
    """<p>The unique identifier of the gateway rule.</p>"""
    gateway_arn: "capo_bedrock_agentcore_control.types.gateway_arn.GatewayArn"
    """<p>The Amazon Resource Name (ARN) of the gateway that the rule belongs to.</p>"""
    priority: (
        "capo_bedrock_agentcore_control.types.gateway_rule_priority.GatewayRulePriority"
    )
    """<p>The priority of the rule. Rules are evaluated in order of priority, with lower numbers evaluated first.</p>"""
    conditions: NotRequired[
        "capo_bedrock_agentcore_control.types.conditions.Conditions"
    ]
    """<p>The conditions that must be met for the rule to apply.</p>"""
    actions: "capo_bedrock_agentcore_control.types.actions.Actions"
    """<p>The actions to take when the rule conditions are met.</p>"""
    description: NotRequired[
        "capo_bedrock_agentcore_control.types.gateway_rule_description.GatewayRuleDescription"
    ]
    """<p>The description of the gateway rule.</p>"""
    created_at: "capo_bedrock_agentcore_control.types.date_timestamp.DateTimestamp"
    """<p>The timestamp when the rule was created.</p>"""
    status: "capo_bedrock_agentcore_control.types.gateway_rule_status.GatewayRuleStatus"
    """<p>The current status of the rule.</p>"""
    system: NotRequired[
        "capo_bedrock_agentcore_control.types.system_managed_block.SystemManagedBlock"
    ]
    """<p>System-managed metadata for rules created by automated processes.</p>"""
    updated_at: NotRequired[
        "capo_bedrock_agentcore_control.types.date_timestamp.DateTimestamp"
    ]
    """<p>The timestamp when the rule was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateGatewayRuleResponse:
    out: UpdateGatewayRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    else:
        out["rule_id"] = ""
    if data.get("gatewayArn") is not None:
        out["gateway_arn"] = data["gatewayArn"]
    else:
        out["gateway_arn"] = ""
    if data.get("priority") is not None:
        out["priority"] = data["priority"]
    else:
        out["priority"] = 0
    if data.get("conditions") is not None:
        import capo_bedrock_agentcore_control.types.conditions

        out["conditions"] = (
            capo_bedrock_agentcore_control.types.conditions._deserialize_json(
                data["conditions"]
            )
        )
    if data.get("actions") is not None:
        import capo_bedrock_agentcore_control.types.actions

        out["actions"] = capo_bedrock_agentcore_control.types.actions._deserialize_json(
            data["actions"]
        )
    else:
        out["actions"] = []
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_bedrock_agentcore_control.types.date_timestamp

        out["created_at"] = (
            capo_bedrock_agentcore_control.types.date_timestamp._deserialize_json(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("status") is not None:
        import capo_bedrock_agentcore_control.types.gateway_rule_status

        out["status"] = (
            capo_bedrock_agentcore_control.types.gateway_rule_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_bedrock_agentcore_control.types.gateway_rule_status.GatewayRuleStatus",
            "",
        )
    if data.get("system") is not None:
        import capo_bedrock_agentcore_control.types.system_managed_block

        out["system"] = (
            capo_bedrock_agentcore_control.types.system_managed_block._deserialize_json(
                data["system"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_bedrock_agentcore_control.types.date_timestamp

        out["updated_at"] = (
            capo_bedrock_agentcore_control.types.date_timestamp._deserialize_json(
                data["updatedAt"]
            )
        )
    return out


def _redact_sensitive(value: UpdateGatewayRuleResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "actions" in value:
        import capo_bedrock_agentcore_control.types.actions

        out["actions"] = capo_bedrock_agentcore_control.types.actions._redact_sensitive(
            value["actions"]
        )
    return out
