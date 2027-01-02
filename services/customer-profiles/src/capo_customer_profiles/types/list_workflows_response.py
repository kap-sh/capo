"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListWorkflowsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.token
    import capo_customer_profiles.types.workflow_list


class ListWorkflowsResponse(TypedDict, closed=True):
    items: NotRequired["capo_customer_profiles.types.workflow_list.WorkflowList"]
    """<p>List containing workflow details.</p>"""
    next_token: NotRequired["capo_customer_profiles.types.token.token"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkflowsResponse:
    out: ListWorkflowsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_customer_profiles.types.workflow_list

        out["items"] = capo_customer_profiles.types.workflow_list._deserialize_json(
            data["Items"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
