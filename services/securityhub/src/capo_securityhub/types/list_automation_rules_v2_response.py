"""Generated from Smithy shape ``com.amazonaws.securityhub#ListAutomationRulesV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.automation_rules_metadata_list_v2
    import capo_securityhub.types.next_token


class ListAutomationRulesV2Response(TypedDict, closed=True):
    rules: NotRequired[
        "capo_securityhub.types.automation_rules_metadata_list_v2.AutomationRulesMetadataListV2"
    ]
    """<p>An array of automation rules.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results. Otherwise, this parameter is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAutomationRulesV2Response:
    out: ListAutomationRulesV2Response = {}  # type: ignore[typeddict-item]
    if data.get("Rules") is not None:
        import capo_securityhub.types.automation_rules_metadata_list_v2

        out["rules"] = (
            capo_securityhub.types.automation_rules_metadata_list_v2._deserialize_json(
                data["Rules"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
