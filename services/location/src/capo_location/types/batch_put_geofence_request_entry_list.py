"""Generated from Smithy shape ``com.amazonaws.location#BatchPutGeofenceRequestEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.batch_put_geofence_request_entry

BatchPutGeofenceRequestEntryList: TypeAlias = list[
    "capo_location.types.batch_put_geofence_request_entry.BatchPutGeofenceRequestEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchPutGeofenceRequestEntryList) -> list:
    import capo_location.types.batch_put_geofence_request_entry

    out: list = []
    for item in value:
        out.append(
            capo_location.types.batch_put_geofence_request_entry._serialize_json(item)
        )
    return out


def _redact_sensitive(value: BatchPutGeofenceRequestEntryList) -> list[Any]:
    import capo_location.types.batch_put_geofence_request_entry

    return [
        capo_location.types.batch_put_geofence_request_entry._redact_sensitive(item)
        for item in value
    ]
