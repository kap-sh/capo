"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbInstanceAssociatedRoles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_instance_associated_role

AwsRdsDbInstanceAssociatedRoles: TypeAlias = list[
    "capo_securityhub.types.aws_rds_db_instance_associated_role.AwsRdsDbInstanceAssociatedRole"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbInstanceAssociatedRoles) -> list:
    import capo_securityhub.types.aws_rds_db_instance_associated_role

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_rds_db_instance_associated_role._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsRdsDbInstanceAssociatedRoles:
    import capo_securityhub.types.aws_rds_db_instance_associated_role

    out: AwsRdsDbInstanceAssociatedRoles = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_rds_db_instance_associated_role._deserialize_json(
                item
            )
        )
    return out
