"""Generated from Smithy shape ``com.amazonaws.s3tables#ReplicationDestinationStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.replication_destination_status_model

ReplicationDestinationStatuses: TypeAlias = list[
    "capo_s3tables.types.replication_destination_status_model.ReplicationDestinationStatusModel"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReplicationDestinationStatuses:
    import capo_s3tables.types.replication_destination_status_model

    out: ReplicationDestinationStatuses = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_s3tables.types.replication_destination_status_model._deserialize_json(
                item
            )
        )
    return out
