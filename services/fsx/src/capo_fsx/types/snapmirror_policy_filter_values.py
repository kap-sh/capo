"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyFilterValues``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy_filter_value

SnapmirrorPolicyFilterValues: TypeAlias = list[
    "capo_fsx.types.snapmirror_policy_filter_value.SnapmirrorPolicyFilterValue"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorPolicyFilterValues) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> SnapmirrorPolicyFilterValues:
    return [item for item in data if item is not None]
