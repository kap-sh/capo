"""Generated from Smithy shape ``com.amazonaws.grafana#ListWorkspacesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.pagination_token
    import capo_grafana.types.workspace_list


class ListWorkspacesResponse(TypedDict, closed=True):
    workspaces: "capo_grafana.types.workspace_list.WorkspaceList"
    """<p>An array of structures that contain some information about the workspaces in the account.</p>"""
    next_token: NotRequired["capo_grafana.types.pagination_token.PaginationToken"]
    """<p>The token to use when requesting the next set of workspaces.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkspacesResponse:
    out: ListWorkspacesResponse = {}  # type: ignore[typeddict-item]
    if data.get("workspaces") is not None:
        import capo_grafana.types.workspace_list

        out["workspaces"] = capo_grafana.types.workspace_list._deserialize_json(
            data["workspaces"]
        )
    else:
        out["workspaces"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: ListWorkspacesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "workspaces" in value:
        import capo_grafana.types.workspace_list

        out["workspaces"] = capo_grafana.types.workspace_list._redact_sensitive(
            value["workspaces"]
        )
    return out
