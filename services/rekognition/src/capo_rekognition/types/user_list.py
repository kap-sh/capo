"""Generated from Smithy shape ``com.amazonaws.rekognition#UserList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.user

UserList: TypeAlias = list["capo_rekognition.types.user.User"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserList:
    import capo_rekognition.types.user

    out: UserList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.user._deserialize_aws_json_1_1(item))
    return out
