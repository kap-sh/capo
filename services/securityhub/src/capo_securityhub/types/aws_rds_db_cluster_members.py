"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbClusterMembers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_cluster_member

AwsRdsDbClusterMembers: TypeAlias = list[
    "capo_securityhub.types.aws_rds_db_cluster_member.AwsRdsDbClusterMember"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbClusterMembers) -> list:
    import capo_securityhub.types.aws_rds_db_cluster_member

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_member._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsRdsDbClusterMembers:
    import capo_securityhub.types.aws_rds_db_cluster_member

    out: AwsRdsDbClusterMembers = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_member._deserialize_json(item)
        )
    return out
