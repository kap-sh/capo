"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbClusterOptionGroupMemberships``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_cluster_option_group_membership

AwsRdsDbClusterOptionGroupMemberships: TypeAlias = list[
    "capo_securityhub.types.aws_rds_db_cluster_option_group_membership.AwsRdsDbClusterOptionGroupMembership"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbClusterOptionGroupMemberships) -> list:
    import capo_securityhub.types.aws_rds_db_cluster_option_group_membership

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_option_group_membership._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsRdsDbClusterOptionGroupMemberships:
    import capo_securityhub.types.aws_rds_db_cluster_option_group_membership

    out: AwsRdsDbClusterOptionGroupMemberships = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_rds_db_cluster_option_group_membership._deserialize_json(
                item
            )
        )
    return out
