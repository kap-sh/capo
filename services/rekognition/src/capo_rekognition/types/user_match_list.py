"""Generated from Smithy shape ``com.amazonaws.rekognition#UserMatchList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.user_match

UserMatchList: TypeAlias = list["capo_rekognition.types.user_match.UserMatch"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UserMatchList:
    import capo_rekognition.types.user_match

    out: UserMatchList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.user_match._deserialize_aws_json_1_1(item))
    return out
