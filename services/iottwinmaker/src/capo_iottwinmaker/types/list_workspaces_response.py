"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ListWorkspacesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.next_token
    import capo_iottwinmaker.types.workspace_summaries


class ListWorkspacesResponse(TypedDict, closed=True):
    workspace_summaries: NotRequired[
        "capo_iottwinmaker.types.workspace_summaries.WorkspaceSummaries"
    ]
    """<p>A list of objects that contain information about the workspaces.</p>"""
    next_token: NotRequired["capo_iottwinmaker.types.next_token.NextToken"]
    """<p>The string that specifies the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkspacesResponse:
    out: ListWorkspacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("workspaceSummaries") is not None:
        import capo_iottwinmaker.types.workspace_summaries

        out["workspace_summaries"] = (
            capo_iottwinmaker.types.workspace_summaries._deserialize_json(
                data["workspaceSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
