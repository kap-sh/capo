"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy_id

SnapmirrorPolicyIds: TypeAlias = list[
    "capo_fsx.types.snapmirror_policy_id.SnapmirrorPolicyId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorPolicyIds) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> SnapmirrorPolicyIds:
    return [item for item in data if item is not None]
