"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbClusterSnapshotDbClusterSnapshotAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_cluster_snapshot_db_cluster_snapshot_attribute

AwsRdsDbClusterSnapshotDbClusterSnapshotAttributes: TypeAlias = list[
    "capo_securityhub.types.aws_rds_db_cluster_snapshot_db_cluster_snapshot_attribute.AwsRdsDbClusterSnapshotDbClusterSnapshotAttribute"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbClusterSnapshotDbClusterSnapshotAttributes) -> list:
    import capo_securityhub.types.aws_rds_db_cluster_snapshot_db_cluster_snapshot_attribute

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_snapshot_db_cluster_snapshot_attribute._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsRdsDbClusterSnapshotDbClusterSnapshotAttributes:
    import capo_securityhub.types.aws_rds_db_cluster_snapshot_db_cluster_snapshot_attribute

    out: AwsRdsDbClusterSnapshotDbClusterSnapshotAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_snapshot_db_cluster_snapshot_attribute._deserialize_json(
                item
            )
        )
    return out
