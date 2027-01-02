"""Generated from Smithy shape ``com.amazonaws.proton#ResourceSyncEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_proton.types.resource_sync_event

ResourceSyncEvents: TypeAlias = list[
    "capo_proton.types.resource_sync_event.ResourceSyncEvent"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResourceSyncEvents:
    import capo_proton.types.resource_sync_event

    out: ResourceSyncEvents = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_proton.types.resource_sync_event._deserialize_aws_json_1_0(item)
        )
    return out
