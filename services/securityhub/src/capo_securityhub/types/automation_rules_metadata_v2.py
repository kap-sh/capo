"""Generated from Smithy shape ``com.amazonaws.securityhub#AutomationRulesMetadataV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_action_type_list_v2
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.rule_order_value_v2
    import capo_securityhub.types.rule_status_v2
    import capo_securityhub.types.timestamp


class AutomationRulesMetadataV2(TypedDict, closed=True):
    rule_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the automation rule.</p>"""
    rule_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ID of the automation rule.</p>"""
    rule_order: NotRequired[
        "capo_securityhub.types.rule_order_value_v2.RuleOrderValueV2"
    ]
    """<p>The value for the rule priority.</p>"""
    rule_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the automation rule.</p>"""
    rule_status: NotRequired["capo_securityhub.types.rule_status_v2.RuleStatusV2"]
    """<p>The status of the automation rule.</p>"""
    description: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>An explanation for the purpose and funcitonality of the automation rule.</p>"""
    actions: NotRequired[
        "capo_securityhub.types.automation_rules_action_type_list_v2.AutomationRulesActionTypeListV2"
    ]
    """<p>The list of action to be performed when the rule criteria is met.</p>"""
    created_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The timestamp for when the automation rule was created.</p>"""
    updated_at: NotRequired["capo_securityhub.types.timestamp.Timestamp"]
    """<p>The timestamp for the most recent modification to the automation rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutomationRulesMetadataV2:
    out: AutomationRulesMetadataV2 = {}  # type: ignore[typeddict-item]
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    if data.get("RuleOrder") is not None:
        out["rule_order"] = float(data["RuleOrder"])
    if data.get("RuleName") is not None:
        out["rule_name"] = data["RuleName"]
    if data.get("RuleStatus") is not None:
        import capo_securityhub.types.rule_status_v2

        out["rule_status"] = capo_securityhub.types.rule_status_v2._deserialize_json(
            data["RuleStatus"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Actions") is not None:
        import capo_securityhub.types.automation_rules_action_type_list_v2

        out["actions"] = (
            capo_securityhub.types.automation_rules_action_type_list_v2._deserialize_json(
                data["Actions"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["created_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_securityhub.types.timestamp

        out["updated_at"] = capo_securityhub.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
