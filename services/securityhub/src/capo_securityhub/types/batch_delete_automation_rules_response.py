"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchDeleteAutomationRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_arns_list
    import capo_securityhub.types.unprocessed_automation_rules_list


class BatchDeleteAutomationRulesResponse(TypedDict, closed=True):
    processed_automation_rules: NotRequired[
        "capo_securityhub.types.automation_rules_arns_list.AutomationRulesArnsList"
    ]
    """<p> A list of properly processed rule ARNs. </p>"""
    unprocessed_automation_rules: NotRequired[
        "capo_securityhub.types.unprocessed_automation_rules_list.UnprocessedAutomationRulesList"
    ]
    """<p> A list of objects containing <code>RuleArn</code>, <code>ErrorCode</code>, and <code>ErrorMessage</code>. This parameter tells you which automation rules the request didn't delete and why. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDeleteAutomationRulesResponse:
    out: BatchDeleteAutomationRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProcessedAutomationRules") is not None:
        import capo_securityhub.types.automation_rules_arns_list

        out["processed_automation_rules"] = (
            capo_securityhub.types.automation_rules_arns_list._deserialize_json(
                data["ProcessedAutomationRules"]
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
