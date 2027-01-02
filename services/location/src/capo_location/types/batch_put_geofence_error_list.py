"""Generated from Smithy shape ``com.amazonaws.location#BatchPutGeofenceErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.batch_put_geofence_error

BatchPutGeofenceErrorList: TypeAlias = list[
    "capo_location.types.batch_put_geofence_error.BatchPutGeofenceError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchPutGeofenceErrorList:
    import capo_location.types.batch_put_geofence_error

    out: BatchPutGeofenceErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_location.types.batch_put_geofence_error._deserialize_json(item))
    return out
