"""Generated from Smithy shape ``com.amazonaws.amp#DescribeAlertManagerDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amp.types.workspace_id


class DescribeAlertManagerDefinitionRequest(TypedDict, closed=True):
    workspace_id: "capo_amp.types.workspace_id.WorkspaceId"
    """<p>The ID of the workspace to retrieve the alert manager definition from.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAlertManagerDefinitionRequest) -> dict:
    out: dict = {}
    return out
