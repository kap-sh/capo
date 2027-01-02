"""Generated from Smithy shape ``com.amazonaws.securityhub#AutomationRulesAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_action_type
    import capo_securityhub.types.automation_rules_finding_fields_update


class AutomationRulesAction(TypedDict, closed=True):
    type: NotRequired[
        "capo_securityhub.types.automation_rules_action_type.AutomationRulesActionType"
    ]
    """<p> Specifies the type of action that Security Hub CSPM takes when a finding matches the defined criteria of a rule. </p>"""
    finding_fields_update: NotRequired[
        "capo_securityhub.types.automation_rules_finding_fields_update.AutomationRulesFindingFieldsUpdate"
    ]
    """<p> Specifies that the automation rule action is an update to a finding field. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AutomationRulesAction) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_securityhub.types.automation_rules_action_type

        out["Type"] = (
            capo_securityhub.types.automation_rules_action_type._serialize_json(
                value["type"]
            )
        )
    if "finding_fields_update" in value:
        import capo_securityhub.types.automation_rules_finding_fields_update

        out["FindingFieldsUpdate"] = (
            capo_securityhub.types.automation_rules_finding_fields_update._serialize_json(
                value["finding_fields_update"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AutomationRulesAction:
    out: AutomationRulesAction = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_securityhub.types.automation_rules_action_type

        out["type"] = (
            capo_securityhub.types.automation_rules_action_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("FindingFieldsUpdate") is not None:
        import capo_securityhub.types.automation_rules_finding_fields_update

        out["finding_fields_update"] = (
            capo_securityhub.types.automation_rules_finding_fields_update._deserialize_json(
                data["FindingFieldsUpdate"]
            )
        )
    return out
