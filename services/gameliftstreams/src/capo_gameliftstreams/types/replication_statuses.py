"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#ReplicationStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gameliftstreams.types.replication_status

ReplicationStatuses: TypeAlias = list[
    "capo_gameliftstreams.types.replication_status.ReplicationStatus"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReplicationStatuses:
    import capo_gameliftstreams.types.replication_status

    out: ReplicationStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gameliftstreams.types.replication_status._deserialize_json(item)
        )
    return out
