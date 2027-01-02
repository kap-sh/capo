"""Generated from Smithy shape ``com.amazonaws.frauddetector#tagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.tag

tagList: TypeAlias = list["capo_frauddetector.types.tag.Tag"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: tagList) -> list:
    import capo_frauddetector.types.tag

    out: list = []
    for item in value:
        out.append(capo_frauddetector.types.tag._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> tagList:
    import capo_frauddetector.types.tag

    out: tagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_frauddetector.types.tag._deserialize_aws_json_1_1(item))
    return out
