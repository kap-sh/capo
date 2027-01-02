"""Generated from Smithy shape ``com.amazonaws.location#ListGeofenceCollectionsResponseEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.list_geofence_collections_response_entry

ListGeofenceCollectionsResponseEntryList: TypeAlias = list[
    "capo_location.types.list_geofence_collections_response_entry.ListGeofenceCollectionsResponseEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListGeofenceCollectionsResponseEntryList:
    import capo_location.types.list_geofence_collections_response_entry

    out: ListGeofenceCollectionsResponseEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_location.types.list_geofence_collections_response_entry._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ListGeofenceCollectionsResponseEntryList) -> list[Any]:
    import capo_location.types.list_geofence_collections_response_entry

    return [
        capo_location.types.list_geofence_collections_response_entry._redact_sensitive(
            item
        )
        for item in value
    ]
