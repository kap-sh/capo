"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsIamInstanceProfileList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_iam_instance_profile

AwsIamInstanceProfileList: TypeAlias = list[
    "capo_securityhub.types.aws_iam_instance_profile.AwsIamInstanceProfile"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsIamInstanceProfileList) -> list:
    import capo_securityhub.types.aws_iam_instance_profile

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_iam_instance_profile._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsIamInstanceProfileList:
    import capo_securityhub.types.aws_iam_instance_profile

    out: AwsIamInstanceProfileList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_iam_instance_profile._deserialize_json(item)
        )
    return out
