"""Generated from Smithy shape ``com.amazonaws.connect#DescribeWorkspaceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.workspace


class DescribeWorkspaceResponse(TypedDict, closed=True):
    workspace: "capo_connect.types.workspace.Workspace"
    """<p>Information about the workspace.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeWorkspaceResponse:
    out: DescribeWorkspaceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Workspace") is not None:
        import capo_connect.types.workspace

        out["workspace"] = capo_connect.types.workspace._deserialize_json(
            data["Workspace"]
        )
    else:
        raise DeserializationError("DescribeWorkspaceResponse.workspace required")
    return out
