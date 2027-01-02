"""Generated from Smithy shape ``com.amazonaws.amp#DescribeLoggingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amp.types.workspace_id


class DescribeLoggingConfigurationRequest(TypedDict, closed=True):
    workspace_id: "capo_amp.types.workspace_id.WorkspaceId"
    """<p>The ID of the workspace to describe the logging configuration for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeLoggingConfigurationRequest) -> dict:
    out: dict = {}
    return out
