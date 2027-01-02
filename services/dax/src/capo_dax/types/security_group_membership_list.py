"""Generated from Smithy shape ``com.amazonaws.dax#SecurityGroupMembershipList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.security_group_membership

SecurityGroupMembershipList: TypeAlias = list[
    "capo_dax.types.security_group_membership.SecurityGroupMembership"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityGroupMembershipList:
    import capo_dax.types.security_group_membership

    out: SecurityGroupMembershipList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dax.types.security_group_membership._deserialize_aws_json_1_1(item)
        )
    return out
