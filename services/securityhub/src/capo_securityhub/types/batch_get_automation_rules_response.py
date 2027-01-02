"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchGetAutomationRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_config_list
    import capo_securityhub.types.unprocessed_automation_rules_list


class BatchGetAutomationRulesResponse(TypedDict, closed=True):
    rules: NotRequired[
        "capo_securityhub.types.automation_rules_config_list.AutomationRulesConfigList"
    ]
    """<p> A list of rule details for the provided rule ARNs. </p>"""
    unprocessed_automation_rules: NotRequired[
        "capo_securityhub.types.unprocessed_automation_rules_list.UnprocessedAutomationRulesList"
    ]
    """<p> A list of objects containing <code>RuleArn</code>, <code>ErrorCode</code>, and <code>ErrorMessage</code>. This parameter tells you which automation rules the request didn't retrieve and why. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetAutomationRulesResponse:
    out: BatchGetAutomationRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rules") is not None:
        import capo_securityhub.types.automation_rules_config_list

        out["rules"] = (
            capo_securityhub.types.automation_rules_config_list._deserialize_json(
                data["Rules"]
            )
        )
    if data.get("UnprocessedAutomationRules") is not None:
        import capo_securityhub.types.unprocessed_automation_rules_list

        out["unprocessed_automation_rules"] = (
            capo_securityhub.types.unprocessed_automation_rules_list._deserialize_json(
                data["UnprocessedAutomationRules"]
            )
        )
    return out
