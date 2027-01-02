"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#SnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.snapshot

SnapshotList: TypeAlias = list["capo_redshift_serverless.types.snapshot.Snapshot"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SnapshotList:
    import capo_redshift_serverless.types.snapshot

    out: SnapshotList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.snapshot._deserialize_aws_json_1_1(item)
        )
    return out
