"""Generated from Smithy shape ``com.amazonaws.grafana#DeleteWorkspaceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_grafana.errors import DeserializationError

if TYPE_CHECKING:
    import capo_grafana.types.workspace_description


class DeleteWorkspaceResponse(TypedDict, closed=True):
    workspace: "capo_grafana.types.workspace_description.WorkspaceDescription"
    """<p>A structure containing information about the workspace that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteWorkspaceResponse:
    out: DeleteWorkspaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("workspace") is not None:
        import capo_grafana.types.workspace_description

        out["workspace"] = capo_grafana.types.workspace_description._deserialize_json(
            data["workspace"]
        )
    else:
        raise DeserializationError("DeleteWorkspaceResponse.workspace required")
    return out


def _redact_sensitive(value: DeleteWorkspaceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "workspace" in value:
        import capo_grafana.types.workspace_description

        out["workspace"] = capo_grafana.types.workspace_description._redact_sensitive(
            value["workspace"]
        )
    return out
