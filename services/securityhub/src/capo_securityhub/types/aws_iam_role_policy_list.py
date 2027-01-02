"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsIamRolePolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_iam_role_policy

AwsIamRolePolicyList: TypeAlias = list[
    "capo_securityhub.types.aws_iam_role_policy.AwsIamRolePolicy"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsIamRolePolicyList) -> list:
    import capo_securityhub.types.aws_iam_role_policy

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.aws_iam_role_policy._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AwsIamRolePolicyList:
    import capo_securityhub.types.aws_iam_role_policy

    out: AwsIamRolePolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.aws_iam_role_policy._deserialize_json(item))
    return out
