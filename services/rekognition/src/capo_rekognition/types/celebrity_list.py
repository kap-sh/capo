"""Generated from Smithy shape ``com.amazonaws.rekognition#CelebrityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.celebrity

CelebrityList: TypeAlias = list["capo_rekognition.types.celebrity.Celebrity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CelebrityList:
    import capo_rekognition.types.celebrity

    out: CelebrityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.celebrity._deserialize_aws_json_1_1(item))
    return out
