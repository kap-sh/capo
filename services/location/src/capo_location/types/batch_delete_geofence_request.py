"""Generated from Smithy shape ``com.amazonaws.location#BatchDeleteGeofenceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_location.types.id_list
    import capo_location.types.resource_name


class BatchDeleteGeofenceRequest(TypedDict, closed=True):
    collection_name: "capo_location.types.resource_name.ResourceName"
    """<p>The geofence collection storing the geofences to be deleted.</p>"""
    geofence_ids: "capo_location.types.id_list.IdList"
    """<p>The batch of geofences to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDeleteGeofenceRequest) -> dict:
    out: dict = {}
    import capo_location.types.id_list

    out["GeofenceIds"] = capo_location.types.id_list._serialize_json(
        value["geofence_ids"]
    )
    return out
