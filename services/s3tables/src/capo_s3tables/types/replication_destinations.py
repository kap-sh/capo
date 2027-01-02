"""Generated from Smithy shape ``com.amazonaws.s3tables#ReplicationDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.replication_destination

ReplicationDestinations: TypeAlias = list[
    "capo_s3tables.types.replication_destination.ReplicationDestination"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReplicationDestinations) -> list:
    import capo_s3tables.types.replication_destination

    out: list = []
    for item in value:
        out.append(capo_s3tables.types.replication_destination._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ReplicationDestinations:
    import capo_s3tables.types.replication_destination

    out: ReplicationDestinations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_s3tables.types.replication_destination._deserialize_json(item))
    return out
