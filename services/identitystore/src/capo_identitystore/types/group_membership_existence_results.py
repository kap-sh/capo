"""Generated from Smithy shape ``com.amazonaws.identitystore#GroupMembershipExistenceResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_identitystore.types.group_membership_existence_result

GroupMembershipExistenceResults: TypeAlias = list[
    "capo_identitystore.types.group_membership_existence_result.GroupMembershipExistenceResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> GroupMembershipExistenceResults:
    import capo_identitystore.types.group_membership_existence_result

    out: GroupMembershipExistenceResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_identitystore.types.group_membership_existence_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
