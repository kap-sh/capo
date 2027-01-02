"""Generated from Smithy shape ``com.amazonaws.codestarconnections#ResourceSyncEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codestar_connections.types.resource_sync_event

ResourceSyncEventList: TypeAlias = list[
    "capo_codestar_connections.types.resource_sync_event.ResourceSyncEvent"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ResourceSyncEventList:
    import capo_codestar_connections.types.resource_sync_event

    out: ResourceSyncEventList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codestar_connections.types.resource_sync_event._deserialize_aws_json_1_0(
                item
            )
        )
    return out
