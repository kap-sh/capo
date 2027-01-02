"""Generated from Smithy shape ``com.amazonaws.securityhub#CrossAccountRoleArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.iam_role_arn

CrossAccountRoleArnList: TypeAlias = list[
    "capo_securityhub.types.iam_role_arn.IamRoleArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CrossAccountRoleArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CrossAccountRoleArnList:
    return [item for item in data if item is not None]
