"""Generated from Smithy shape ``com.amazonaws.location#DeleteGeofenceCollectionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.resource_name


class DeleteGeofenceCollectionRequest(TypedDict, closed=True):
    collection_name: "capo_location.types.resource_name.ResourceName"
    """<p>The name of the geofence collection to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteGeofenceCollectionRequest) -> dict:
    out: dict = {}
    return out
