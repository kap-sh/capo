"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabaseSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_snapshot

RelationalDatabaseSnapshotList: TypeAlias = list[
    "capo_lightsail.types.relational_database_snapshot.RelationalDatabaseSnapshot"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelationalDatabaseSnapshotList:
    import capo_lightsail.types.relational_database_snapshot

    out: RelationalDatabaseSnapshotList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.relational_database_snapshot._deserialize_aws_json_1_1(
                item
            )
        )
    return out
