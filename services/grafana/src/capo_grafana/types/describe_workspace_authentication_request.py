"""Generated from Smithy shape ``com.amazonaws.grafana#DescribeWorkspaceAuthenticationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.workspace_id


class DescribeWorkspaceAuthenticationRequest(TypedDict, closed=True):
    workspace_id: "capo_grafana.types.workspace_id.WorkspaceId"
    """<p>The ID of the workspace to return authentication information about.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeWorkspaceAuthenticationRequest) -> dict:
    out: dict = {}
    return out
