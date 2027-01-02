"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbClusterAssociatedRoles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_cluster_associated_role

AwsRdsDbClusterAssociatedRoles: TypeAlias = list[
    "capo_securityhub.types.aws_rds_db_cluster_associated_role.AwsRdsDbClusterAssociatedRole"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbClusterAssociatedRoles) -> list:
    import capo_securityhub.types.aws_rds_db_cluster_associated_role

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_associated_role._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsRdsDbClusterAssociatedRoles:
    import capo_securityhub.types.aws_rds_db_cluster_associated_role

    out: AwsRdsDbClusterAssociatedRoles = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_associated_role._deserialize_json(
                item
            )
        )
    return out
