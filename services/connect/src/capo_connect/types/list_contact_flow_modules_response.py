"""Generated from Smithy shape ``com.amazonaws.connect#ListContactFlowModulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_modules_summary_list
    import capo_connect.types.next_token


class ListContactFlowModulesResponse(TypedDict, closed=True):
    contact_flow_modules_summary_list: NotRequired[
        "capo_connect.types.contact_flow_modules_summary_list.ContactFlowModulesSummaryList"
    ]
    """<p>Information about the flow module.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListContactFlowModulesResponse:
    out: ListContactFlowModulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowModulesSummaryList") is not None:
        import capo_connect.types.contact_flow_modules_summary_list

        out["contact_flow_modules_summary_list"] = (
            capo_connect.types.contact_flow_modules_summary_list._deserialize_json(
                data["ContactFlowModulesSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
