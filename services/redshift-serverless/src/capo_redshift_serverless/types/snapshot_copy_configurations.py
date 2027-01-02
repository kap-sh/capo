"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#SnapshotCopyConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.snapshot_copy_configuration

SnapshotCopyConfigurations: TypeAlias = list[
    "capo_redshift_serverless.types.snapshot_copy_configuration.SnapshotCopyConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SnapshotCopyConfigurations:
    import capo_redshift_serverless.types.snapshot_copy_configuration

    out: SnapshotCopyConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.snapshot_copy_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
