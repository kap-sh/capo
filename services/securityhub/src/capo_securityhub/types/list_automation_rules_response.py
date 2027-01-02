"""Generated from Smithy shape ``com.amazonaws.securityhub#ListAutomationRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_metadata_list
    import capo_securityhub.types.next_token


class ListAutomationRulesResponse(TypedDict, closed=True):
    automation_rules_metadata: NotRequired[
        "capo_securityhub.types.automation_rules_metadata_list.AutomationRulesMetadataList"
    ]
    """<p> Metadata for rules in the calling account. The response includes rules with a <code>RuleStatus</code> of <code>ENABLED</code> and <code>DISABLED</code>. </p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p> A pagination token for the response. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAutomationRulesResponse:
    out: ListAutomationRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AutomationRulesMetadata") is not None:
        import capo_securityhub.types.automation_rules_metadata_list

        out["automation_rules_metadata"] = (
            capo_securityhub.types.automation_rules_metadata_list._deserialize_json(
                data["AutomationRulesMetadata"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
