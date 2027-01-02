"""Generated from Smithy shape ``com.amazonaws.grafana#DescribeWorkspaceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.workspace_id


class DescribeWorkspaceRequest(TypedDict, closed=True):
    workspace_id: "capo_grafana.types.workspace_id.WorkspaceId"
    """<p>The ID of the workspace to display information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeWorkspaceRequest) -> dict:
    out: dict = {}
    return out
