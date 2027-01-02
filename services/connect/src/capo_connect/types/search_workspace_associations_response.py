"""Generated from Smithy shape ``com.amazonaws.connect#SearchWorkspaceAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.approximate_total_count
    import capo_connect.types.next_token
    import capo_connect.types.workspace_association_search_summary_list


class SearchWorkspaceAssociationsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""
    workspace_associations: NotRequired[
        "capo_connect.types.workspace_association_search_summary_list.WorkspaceAssociationSearchSummaryList"
    ]
    """<p>A list of workspace associations that match the search criteria.</p>"""
    approximate_total_count: NotRequired[
        "capo_connect.types.approximate_total_count.ApproximateTotalCount"
    ]
    """<p>The approximate total number of workspace associations that match the search criteria.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchWorkspaceAssociationsResponse:
    out: SearchWorkspaceAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("WorkspaceAssociations") is not None:
        import capo_connect.types.workspace_association_search_summary_list

        out["workspace_associations"] = (
            capo_connect.types.workspace_association_search_summary_list._deserialize_json(
                data["WorkspaceAssociations"]
            )
        )
    if data.get("ApproximateTotalCount") is not None:
        out["approximate_total_count"] = data["ApproximateTotalCount"]
    return out
