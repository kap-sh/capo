"""Generated from Smithy shape ``com.amazonaws.efs#DeleteAccessPointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_efs.types.access_point_id


class DeleteAccessPointRequest(TypedDict, closed=True):
    access_point_id: "capo_efs.types.access_point_id.AccessPointId"
    """<p>The ID of the access point that you want to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAccessPointRequest) -> dict:
    out: dict = {}
    return out
