"""Generated from Smithy shape ``com.amazonaws.securityhub#BatchGetAutomationRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_arns_list


class BatchGetAutomationRulesRequest(TypedDict, closed=True):
    automation_rules_arns: NotRequired[
        "capo_securityhub.types.automation_rules_arns_list.AutomationRulesArnsList"
    ]
    """<p> A list of rule ARNs to get details for. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchGetAutomationRulesRequest) -> dict:
    out: dict = {}
    if "automation_rules_arns" in value:
        import capo_securityhub.types.automation_rules_arns_list

        out["AutomationRulesArns"] = (
            capo_securityhub.types.automation_rules_arns_list._serialize_json(
                value["automation_rules_arns"]
            )
        )
    return out
