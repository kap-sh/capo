"""Generated from Smithy shape ``com.amazonaws.identitystore#GroupMemberships``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_identitystore.types.group_membership

GroupMemberships: TypeAlias = list[
    "capo_identitystore.types.group_membership.GroupMembership"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GroupMemberships:
    import capo_identitystore.types.group_membership

    out: GroupMemberships = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_identitystore.types.group_membership._deserialize_aws_json_1_1(item)
        )
    return out
