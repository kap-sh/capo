"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#GetEnvironmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.environment_id


class GetEnvironmentRequest(TypedDict, closed=True):
    id: "capo_workspaces_thin_client.types.environment_id.EnvironmentId"
    """<p>The ID of the environment for which to return information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetEnvironmentRequest) -> dict:
    out: dict = {}
    return out
