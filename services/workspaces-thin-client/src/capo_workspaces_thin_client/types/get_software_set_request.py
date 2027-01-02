"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#GetSoftwareSetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.software_set_id


class GetSoftwareSetRequest(TypedDict, closed=True):
    id: "capo_workspaces_thin_client.types.software_set_id.SoftwareSetId"
    """<p>The ID of the software set for which to return information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSoftwareSetRequest) -> dict:
    out: dict = {}
    return out
