"""Generated from Smithy shape ``com.amazonaws.connect#ListContactFlowModuleAliasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_flow_module_alias_summary_list
    import capo_connect.types.next_token


class ListContactFlowModuleAliasesResponse(TypedDict, closed=True):
    contact_flow_module_alias_summary_list: NotRequired[
        "capo_connect.types.contact_flow_module_alias_summary_list.ContactFlowModuleAliasSummaryList"
    ]
    """<p>Information about the flow module aliases.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListContactFlowModuleAliasesResponse:
    out: ListContactFlowModuleAliasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactFlowModuleAliasSummaryList") is not None:
        import capo_connect.types.contact_flow_module_alias_summary_list

        out["contact_flow_module_alias_summary_list"] = (
            capo_connect.types.contact_flow_module_alias_summary_list._deserialize_json(
                data["ContactFlowModuleAliasSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
