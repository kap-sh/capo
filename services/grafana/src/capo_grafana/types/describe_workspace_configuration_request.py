"""Generated from Smithy shape ``com.amazonaws.grafana#DescribeWorkspaceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.workspace_id


class DescribeWorkspaceConfigurationRequest(TypedDict, closed=True):
    workspace_id: "capo_grafana.types.workspace_id.WorkspaceId"
    """<p>The ID of the workspace to get configuration information for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeWorkspaceConfigurationRequest) -> dict:
    out: dict = {}
    return out
