"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorPolicyRetentionRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_policy_retention_rule

SnapmirrorPolicyRetentionRules: TypeAlias = list[
    "capo_fsx.types.snapmirror_policy_retention_rule.SnapmirrorPolicyRetentionRule"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SnapmirrorPolicyRetentionRules) -> list:
    import capo_fsx.types.snapmirror_policy_retention_rule

    out: list = []
    for item in value:
        out.append(
            capo_fsx.types.snapmirror_policy_retention_rule._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SnapmirrorPolicyRetentionRules:
    import capo_fsx.types.snapmirror_policy_retention_rule

    out: SnapmirrorPolicyRetentionRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fsx.types.snapmirror_policy_retention_rule._deserialize_aws_json_1_1(
                item
            )
        )
    return out
