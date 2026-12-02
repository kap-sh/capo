"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#RoleAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.role_association_entry

RoleAssociationList: TypeAlias = list[
    "capo_redshift_serverless.types.role_association_entry.RoleAssociationEntry"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RoleAssociationList) -> list:
    import capo_redshift_serverless.types.role_association_entry

    out: list = []
    for item in value:
        out.append(
            capo_redshift_serverless.types.role_association_entry.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> RoleAssociationList:
    import capo_redshift_serverless.types.role_association_entry

    out: RoleAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.role_association_entry.deserialize_aws_json_1_1(
                item
            )
        )
    return out
